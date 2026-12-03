#!/usr/bin/env python3
"""Sort bounce messages into groups by SMTP code and give a verdict per sending domain.

Input: a CSV with one row per bounce. Column names are matched loosely:
  sending domain : sending_domain | domain | from_domain | sender | from | mailbox
                   (an address like ana@trysample.com is reduced to trysample.com)
  status code    : code | status | smtp_code | enhanced_code   (optional)
  message        : message | diagnostic | reason | error | bounce_message | response
At least the message or the code column must exist.

Optional: --sends FILE   CSV with columns domain,sends (emails sent in the same window)
          --auth-ok D1,D2  domains where SPF, DKIM and DMARC are known to pass
          --json          machine-readable output

Groups:
  list        the address is bad (5.1.x user unknown, disabled mailbox, no such domain)
  auth        authentication or policy refusal (SPF / DKIM / DMARC / PTR / TLS) - fixable
  reputation  refused as spam / poor reputation, no auth problem named
  blocklist   names a blocklist (Spamhaus, Barracuda, SpamCop...) or a banned sender/IP
  throttle    any 4.x.x temporary deferral or rate limit - slow down, never cancel
  noise       mailbox full, message too large, restricted group, auto-reply: not a signal
  unknown     could not be classified - read these by hand

Verdict rules (floors before verdicts):
  * bounce rate is judged only with 50+ sends; composition only with 30+ classified bounces
  * bounce rate over 5%                 -> STOP the campaign first, classify second
  * blocklist share over 20%            -> blocklisted: likely burned, regardless of rate
  * most bounces list-side              -> list problem: re-verify, fix the source
  * most auth                           -> auth problem: fix DNS (run check_auth.py)
  * most reputation, auth known clean   -> suspect burned: run a placement + control test
  * most throttle                       -> volume too high: cut volume, retry later
Shares exclude noise and unknown.

Example:
  python3 classify_bounces.py bounces.csv --sends sends.csv --auth-ok trysample.com
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict

CODE_RE = re.compile(r"(?<![\d.])([245])\.(\d{1,3})\.(\d{1,3})(?![\d.])")
BASIC_RE = re.compile(r"\b([45]\d\d)\b")

BLOCKLIST_WORDS = ("spamhaus", "barracuda", "spamcop", "sorbs", "uceprotect", "blocklist",
                   "blacklist", "block list", "black list", "dnsbl", "rbl", "listed at", "listed in",
                   "banned sender", "banned sending ip")
AUTH_WORDS = ("spf", "dkim", "dmarc", "authenticat", "reverse dns", "ptr record", "tls",
              "not authorized to send", "sender policy")
REPUTATION_WORDS = ("spam", "unsolicited", "reputation", "suspicious", "policy reasons",
                    "content rejected", "message rejected", "blocked")
LIST_WORDS = ("user unknown", "unknown user", "does not exist", "doesn't exist", "no such user",
              "no such recipient", "recipient not found", "address rejected", "invalid recipient",
              "mailbox unavailable", "mailbox not found", "account disabled", "account has been disabled",
              "inactive", "no mailbox", "not a valid", "address not found", "domain not found",
              "host not found", "unrouteable")
NOISE_WORDS = ("mailbox full", "quota", "over quota", "too large", "size limit", "message size",
               "distribution group", "restricted", "auto-reply", "out of office", "autoreply",
               "not allowed to send to this group")

LIST_CODES = {"5.1.1", "5.1.2", "5.1.3", "5.1.6", "5.1.10", "5.2.1", "5.4.1", "5.4.4", "5.5.1"}
NOISE_CODES = {"5.2.2", "5.2.3", "5.3.4", "5.7.124", "5.7.133", "5.7.134", "5.7.135", "5.7.136"}
BLOCKLIST_CODES = {"5.7.511", "5.7.606", "5.7.607", "5.7.608"}
# Google 4/5.7.23-5.7.32 (PTR, SPF, TLS, DKIM, DMARC, alignment), 5.7.26 unauthenticated,
# Microsoft 5.7.509 (DMARC) and 5.7.515 (required authentication level).
AUTH_CODES = {f"5.7.{i}" for i in range(23, 33)} | {"5.7.509", "5.7.515"}

GROUPS = ["list", "auth", "reputation", "blocklist", "throttle", "noise", "unknown"]


def has(text, words):
    return any(w in text for w in words)


def classify(code_field, message):
    text = f"{code_field} {message}".lower()
    m = CODE_RE.search(text)
    code = ".".join(m.groups()) if m else ""
    basic = BASIC_RE.search(text)
    basic = basic.group(1) if basic else ""

    if code.startswith("4") or (not code and basic.startswith("4")):
        if has(text, BLOCKLIST_WORDS):
            return "blocklist", code or basic
        return "throttle", code or basic
    if code in BLOCKLIST_CODES or has(text, BLOCKLIST_WORDS):
        return "blocklist", code
    if code in NOISE_CODES or has(text, NOISE_WORDS):
        return "noise", code
    if code in AUTH_CODES or (code.startswith("5.7") and has(text, AUTH_WORDS)):
        return "auth", code
    if code in LIST_CODES or has(text, LIST_WORDS):
        return "list", code
    if code.startswith("5.7") or has(text, REPUTATION_WORDS):
        if has(text, AUTH_WORDS):
            return "auth", code
        return "reputation", code
    if code.startswith("5.1"):
        return "list", code
    return "unknown", code or basic


def pick(headers, names):
    low = {h.lower().strip(): h for h in headers}
    for n in names:
        if n in low:
            return low[n]
    return None


def domain_of(value):
    v = (value or "").strip().lower()
    m = re.search(r"[\w.+-]+@([\w.-]+\.[a-z]{2,})", v)
    if m:
        return m.group(1)
    return v or "(unknown)"


def composition(counts, classified, auth_ok):
    share = {g: counts[g] / classified for g in ("list", "auth", "reputation", "blocklist", "throttle")}
    top = max(share, key=share.get)
    if share["blocklist"] > 0.20:
        return share, "blocklisted", ("Over 20% of bounces name a blocklist. Treat the domain as burned: stop it, "
                                      "check which list, swap in a warmed reserve. DNS fixes will not help.")
    if top == "list":
        return share, "list problem", ("Mostly bad addresses. Do not replace the domain. Re-verify the list, "
                                       "handle catch-all and role addresses, flag the data source.")
    if top == "auth":
        return share, "auth problem (fixable)", ("Mostly authentication / policy refusals. Run check_auth.py "
                                                 "and fix SPF, DKIM and DMARC alignment before sending more.")
    if top == "reputation":
        if auth_ok:
            return share, "suspect burned", ("Spam / reputation refusals with clean auth. Run a seed placement "
                                             "test and the control-inbox test before retiring the domain.")
        return share, "reputation, auth unknown", ("Check auth first (check_auth.py); if it is clean, run a "
                                                   "placement test and the control-inbox test.")
    if top == "throttle":
        return share, "throttled", ("Temporary deferrals. Cut daily volume, spread sends, retry; never cancel "
                                    "a domain for this.")
    return share, "mixed", "No single cause. Read the unknown rows by hand and run a placement test."


def verdict(counts, sends, auth_ok):
    classified = sum(counts[g] for g in GROUPS if g not in ("noise", "unknown"))
    total = sum(counts.values())
    hard = total - counts["throttle"] - counts["noise"]
    out = {"bounces": total, "classified": classified}
    notes = []
    stop = False
    if sends:
        out["sends"] = sends
        out["bounce_rate"] = round(hard / sends, 4)
        if sends < 50:
            notes.append(f"Bounce rate not judged: {sends} sends (need 50).")
        elif hard / sends > 0.05:
            stop = True
            notes.append("Bounce rate over 5%: pause this domain's campaigns now, then diagnose.")
    if classified < 30:
        v = "insufficient data"
        notes.append(f"Only {classified} classified bounces (need 30) to read the cause.")
        if not stop:
            notes.append("Do not retire the domain on this evidence; re-check after more sends.")
        if counts["auth"]:
            notes.append(f"{counts['auth']} auth/policy refusals seen: run check_auth.py now "
                         "(checking and fixing DNS is safe at any sample size).")
        if counts["blocklist"]:
            notes.append(f"{counts['blocklist']} blocklist mentions: look the domain up on the named list now.")
    else:
        share, v, nxt = composition(counts, classified, auth_ok)
        out["shares"] = {g: round(x, 3) for g, x in share.items()}
        notes.append(nxt)
    out["verdict"] = f"STOP + {v}" if stop else v
    out["next"] = " ".join(notes)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog=__doc__.split("\n", 2)[2],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", help="bounce CSV ('-' for stdin)")
    ap.add_argument("--sends", help="CSV with domain,sends")
    ap.add_argument("--auth-ok", default="", help="comma-separated domains with verified auth")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    fh = sys.stdin if a.csv == "-" else open(a.csv, newline="", encoding="utf-8-sig")
    reader = csv.DictReader(fh)
    if not reader.fieldnames:
        sys.exit("error: empty CSV")
    dcol = pick(reader.fieldnames, ["sending_domain", "domain", "from_domain", "sender", "from", "mailbox",
                                    "sender_email", "from_email"])
    ccol = pick(reader.fieldnames, ["code", "status", "smtp_code", "enhanced_code", "status_code"])
    mcol = pick(reader.fieldnames, ["message", "diagnostic", "reason", "error", "bounce_message", "response",
                                    "smtp_response", "description"])
    if not (ccol or mcol):
        sys.exit("error: need a message or code column (see --help)")

    counts = defaultdict(Counter)
    codes = defaultdict(Counter)
    unknown_samples = []
    for row in reader:
        d = domain_of(row.get(dcol, "")) if dcol else "(all)"
        g, code = classify(row.get(ccol, "") if ccol else "", row.get(mcol, "") if mcol else "")
        counts[d][g] += 1
        if code:
            codes[d][code] += 1
        if g == "unknown" and len(unknown_samples) < 5:
            unknown_samples.append((row.get(mcol, "") if mcol else row.get(ccol, ""))[:120])

    sends = {}
    if a.sends:
        with open(a.sends, newline="", encoding="utf-8-sig") as sf:
            for r in csv.DictReader(sf):
                k = {x.lower(): x for x in r}
                dom = domain_of(r.get(k.get("domain", ""), "") or r.get(k.get("sending_domain", ""), ""))
                try:
                    sends[dom] = int(float(r.get(k.get("sends", ""), 0)))
                except ValueError:
                    pass
    auth_ok = {x.strip().lower() for x in a.auth_ok.split(",") if x.strip()}

    report = {}
    for d in sorted(counts):
        r = verdict(counts[d], sends.get(d), d in auth_ok)
        r["groups"] = {g: counts[d][g] for g in GROUPS if counts[d][g]}
        r["top_codes"] = codes[d].most_common(5)
        report[d] = r

    if a.json:
        print(json.dumps({"domains": report, "unknown_samples": unknown_samples}, indent=2))
        return 0
    for d, r in report.items():
        print(f"== {d} ==")
        line = f"  bounces {r['bounces']} (classified {r['classified']})"
        if "sends" in r:
            line += f", sends {r['sends']}, hard-bounce rate {r['bounce_rate']:.1%}"
        print(line)
        print("  groups: " + ", ".join(f"{g} {n}" for g, n in r["groups"].items()))
        if r["top_codes"]:
            print("  top codes: " + ", ".join(f"{c} x{n}" for c, n in r["top_codes"]))
        print(f"  VERDICT: {r['verdict']}")
        print(f"  NEXT: {r['next']}")
        print()
    if unknown_samples:
        print("Unclassified examples (read by hand):")
        for s in unknown_samples:
            print("  - " + s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
