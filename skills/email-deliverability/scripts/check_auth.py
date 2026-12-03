#!/usr/bin/env python3
"""Check a sending domain's SPF, DMARC, DKIM and MX records with `dig` (read-only DNS).

This is the only script in the skill that uses the network: it runs `dig` lookups
and nothing else. It changes nothing.

Usage:
  python3 check_auth.py trysample.com
  python3 check_auth.py trysample.com getsample.co --selector s2048 --json
  python3 check_auth.py --file domains.txt          (one domain per line)

What it reports per domain:
  SPF    exactly one "v=spf1" TXT record; ends in ~all or -all (never +all);
         DNS-lookup count (include, a, mx, ptr, exists, redirect), followed
         through nested includes, against the limit of 10 set by RFC 7208
  DMARC  TXT at _dmarc.<domain>: policy p=, rua= reporting address, pct=, alignment
  DKIM   tries many common selectors (google, selector1, selector2, k1, s1, ...)
         as TXT AND CNAME: Microsoft 365 publishes CNAMEs at selector1/selector2,
         so a TXT-only check reports working DKIM as missing. Add your sending
         tool's selector with --selector if it is not in the list. A selector
         that is not found does not prove DKIM is broken: the real test is the
         DKIM-Signature header (s= and d=) of a message you sent.
  MX     who hosts the domain's inbound mail (Google, Microsoft, other)

Exit code 0 when all checked domains pass SPF and DMARC and have at least one
DKIM selector found, 1 otherwise, 2 on usage error.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

DOMAIN_RE = re.compile(r"^(?=.{1,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")
SELECTORS = ["google", "selector1", "selector2", "default", "dkim", "mail", "smtp", "k1", "k2", "k3",
             "s1", "s2", "s1024", "s2048", "sig1", "fm1", "fm2", "fm3", "zmail", "zoho", "mxvault",
             "protonmail", "protonmail2", "protonmail3", "mailjet", "mandrill", "everlytickey1",
             "everlytickey2", "turbo-smtp", "pm", "smtpapi", "dk", "key1", "key2", "x"]
LOOKUP_MECH = re.compile(r"^(?:[+\-~?])?(include:|a\b|a:|a/|mx\b|mx:|mx/|ptr\b|ptr:|exists:)", re.I)


def dig(name, rtype):
    try:
        r = subprocess.run(["dig", "+short", "+time=3", "+tries=2", rtype, name],
                           capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        return None
    if r.returncode != 0:
        return None
    return [ln.strip() for ln in r.stdout.splitlines() if ln.strip() and not ln.startswith(";")]


def txt_join(line):
    # dig prints long TXT records as several quoted chunks: "abc" "def"
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', line)
    return "".join(parts) if parts else line


def txt_records(name):
    out = dig(name, "TXT")
    if out is None:
        return None
    return [txt_join(x) for x in out if x.startswith('"')]


def spf_lookups(record, depth=0, seen=None):
    """Count DNS-querying terms, following include: and redirect=."""
    seen = seen if seen is not None else set()
    count = 0
    for term in record.split()[1:]:
        t = term.lower()
        if LOOKUP_MECH.match(t):
            count += 1
            if "include:" in t and depth < 10:
                target = t.split("include:", 1)[1]
                if target not in seen:
                    seen.add(target)
                    sub = [r for r in (txt_records(target) or []) if r.lower().startswith("v=spf1")]
                    if sub:
                        count += spf_lookups(sub[0], depth + 1, seen)
        elif t.startswith("redirect="):
            count += 1
            target = t.split("=", 1)[1]
            if target not in seen and depth < 10:
                seen.add(target)
                sub = [r for r in (txt_records(target) or []) if r.lower().startswith("v=spf1")]
                if sub:
                    count += spf_lookups(sub[0], depth + 1, seen)
    return count


def check_spf(domain):
    recs = txt_records(domain)
    if recs is None:
        return {"status": "error", "issues": ["DNS lookup failed"]}
    spf = [r for r in recs if r.lower().startswith("v=spf1")]
    res = {"records": spf, "issues": []}
    if not spf:
        res["status"] = "fail"
        res["issues"].append("no SPF record")
        return res
    if len(spf) > 1:
        res["issues"].append(f"{len(spf)} SPF records: there must be exactly one (merge them)")
    rec = spf[0].lower()
    if "+all" in rec.split() or rec.rstrip().endswith(" all"):
        res["issues"].append("'+all' / 'all' lets anyone send as you: use ~all or -all")
    elif not re.search(r"[~\-?]all\b", rec) and "redirect=" not in rec:
        res["issues"].append("no ~all / -all at the end")
    elif "?all" in rec:
        res["issues"].append("'?all' is neutral and gives no protection: use ~all or -all")
    n = spf_lookups(spf[0])
    res["dns_lookups"] = n
    if n > 10:
        res["issues"].append(f"{n} DNS lookups: over the RFC 7208 limit of 10, SPF will permerror")
    if re.fullmatch(r"v=spf1\s+-all", rec.strip()):
        res["note"] = "'v=spf1 -all' declares that this domain sends no mail at all"
    res["status"] = "pass" if not res["issues"] else ("fail" if len(spf) > 1 or n > 10 else "warn")
    return res


def parse_tags(rec):
    tags = {}
    for part in rec.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            tags[k.strip().lower()] = v.strip()
    return tags


def check_dmarc(domain):
    recs = txt_records(f"_dmarc.{domain}")
    if recs is None:
        return {"status": "error", "issues": ["DNS lookup failed"]}
    dm = [r for r in recs if r.lower().startswith("v=dmarc1")]
    res = {"records": dm, "issues": []}
    if not dm:
        res["status"] = "fail"
        res["issues"].append("no DMARC record at _dmarc." + domain + " (bulk senders to Gmail, Yahoo and "
                             "Outlook.com need at least p=none)")
        return res
    if len(dm) > 1:
        res["issues"].append("more than one DMARC record: receivers will ignore both")
    t = parse_tags(dm[0])
    res["policy"] = t.get("p", "(missing)")
    res["rua"] = t.get("rua", "")
    res["pct"] = t.get("pct", "100")
    res["alignment"] = {"dkim": t.get("adkim", "r"), "spf": t.get("aspf", "r")}
    if res["policy"] not in ("none", "quarantine", "reject"):
        res["issues"].append("p= tag missing or invalid")
    if not res["rua"]:
        res["issues"].append("no rua= address: you get no aggregate reports to read")
    if res["policy"] == "none":
        res["note"] = "p=none meets the provider minimum; move to quarantine, then reject, once reports are clean"
    res["status"] = "fail" if len(dm) > 1 or res["policy"] == "(missing)" else ("warn" if res["issues"] else "pass")
    return res


def probe_selector(domain, sel):
    name = f"{sel}._domainkey.{domain}"
    cname = dig(name, "CNAME") or []
    txt = txt_records(name) or []
    key = [t for t in txt if "p=" in t or "v=dkim1" in t.lower()]
    if not (cname or key):
        return None
    entry = {"selector": sel}
    if cname:
        entry["cname"] = cname[0]
    if key:
        entry["txt"] = (key[0][:60] + "...") if len(key[0]) > 60 else key[0]
        if re.search(r"\bp=\s*(;|$)", key[0]):
            entry["revoked"] = True
    return entry


def check_dkim(domain, extra):
    sels = list(dict.fromkeys(extra + SELECTORS))
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda s: probe_selector(domain, s), sels + ["no-such-selector-x7q2"]))
    wildcard = results[-1] is not None
    found = [r for r in results[:-1] if r]
    res = {"found": found}
    if wildcard:
        res["status"] = "wildcard"
        res["found"] = []
        res["note"] = ("a wildcard record answers every selector, so the common-selector scan proves nothing; "
                       "read the s= value of a sent message's DKIM-Signature header")
        if results[-1].get("revoked"):
            res["note"] += " (the wildcard is an empty key: this domain declares it does not sign mail)"
        return res
    live = [r for r in found if not r.get("revoked")]
    if live:
        res["status"] = "pass"
    elif found:
        res["status"] = "revoked"
        res["note"] = "only empty (revoked) keys found"
    else:
        res["status"] = "not found"
        res["note"] = ("no DKIM key at the common selectors; check the s= value in a sent message's "
                       "DKIM-Signature header and re-run with --selector")
    return res


def check_mx(domain):
    mx = dig(domain, "MX") or []
    hosts = [m.split()[-1].rstrip(".").lower() for m in mx if m.split()]
    joined = " ".join(hosts)
    if "google.com" in joined or "googlemail.com" in joined:
        provider = "Google"
    elif "outlook.com" in joined or "office365" in joined:
        provider = "Microsoft"
    elif hosts:
        provider = "other"
    else:
        provider = "none"
    return {"hosts": hosts, "provider": provider}


def check(domain, extra):
    return {"domain": domain, "spf": check_spf(domain), "dmarc": check_dmarc(domain),
            "dkim": check_dkim(domain, extra), "mx": check_mx(domain)}


def show(r):
    print(f"== {r['domain']} ==")
    s = r["spf"]
    print(f"  SPF   {s['status'].upper():<9} {s.get('records', [''])[0] if s.get('records') else ''}")
    if "dns_lookups" in s:
        print(f"        DNS lookups: {s['dns_lookups']}/10")
    for i in s["issues"]:
        print(f"        ! {i}")
    if s.get("note"):
        print(f"        - {s['note']}")
    d = r["dmarc"]
    print(f"  DMARC {d['status'].upper():<9} {d.get('records', [''])[0] if d.get('records') else ''}")
    for i in d["issues"]:
        print(f"        ! {i}")
    if d.get("note"):
        print(f"        - {d['note']}")
    k = r["dkim"]
    sels = ", ".join(e["selector"] + (" (CNAME)" if "cname" in e else "") + (" REVOKED" if e.get("revoked") else "")
                     for e in k["found"])
    print(f"  DKIM  {k['status'].upper():<9} {sels}")
    if k.get("note"):
        print(f"        - {k['note']}")
    m = r["mx"]
    print(f"  MX    {m['provider']:<9} {', '.join(m['hosts'][:3])}")
    print()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog=__doc__.split("\n", 2)[2],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("domains", nargs="*")
    ap.add_argument("--file", help="file with one domain per line")
    ap.add_argument("--selector", action="append", default=[], help="extra DKIM selector to try (repeatable)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not shutil.which("dig"):
        print("error: the 'dig' command is not installed (macOS has it; on Debian/Ubuntu: dnsutils)",
              file=sys.stderr)
        return 2
    domains = list(a.domains)
    if a.file:
        with open(a.file, encoding="utf-8") as fh:
            domains += [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
    domains = [d.lower().strip().rstrip(".") for d in domains]
    domains = [re.sub(r"^.*@", "", d) for d in domains]
    bad = [d for d in domains if not DOMAIN_RE.match(d)]
    if bad or not domains:
        print(f"error: give one or more valid domains (bad: {bad})", file=sys.stderr)
        return 2
    selectors = [s for s in a.selector if re.match(r"^[A-Za-z0-9._-]{1,63}$", s)]
    results = [check(d, selectors) for d in domains]
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            show(r)
    ok = all(r["spf"]["status"] in ("pass", "warn") and r["dmarc"]["status"] in ("pass", "warn")
             and r["dkim"]["status"] == "pass" for r in results)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
