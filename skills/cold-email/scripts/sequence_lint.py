#!/usr/bin/env python3
"""Lint a cold email, DM or multi-touch sequence for common problems.

Reads a plain-text or markdown file and prints findings with line numbers:
length, number of asks, links, AI-tell patterns, spammy formatting, unresolved
merge fields, self-focus, and a missing opt-out line in cold email.

How the file is split into touches
  A new touch starts at a markdown heading (a line starting with '#'), at a line
  that is only '---' (or '***'), or at a 'Subject:' line that follows body text.
  A file with none of these is treated as a single touch. Heading lines are
  labels and are not counted as copy. A line starting with 'Subject:' is the
  subject of that touch. Lines starting with '>' are read as copy with the '>'
  removed, so pasted quoted drafts work.

Severity
  error  likely to cost replies or break a rule (missing opt-out, broken merge
         field, fake Re:/Fwd:, link in a cold touch 1 ...)
  warn   worth fixing or justifying
  info   a heads-up (placeholders to fill, counts)

Exit code: 1 if any error (or any warn with --strict), else 0.

This script only reads the file you give it. It makes no network calls and
sends nothing. Python 3 standard library only.
"""

import argparse
import json
import re
import sys

# ---------------------------------------------------------------- patterns --

# AI-tell patterns. These match shapes of sentences, not ordinary words.
AI_TELLS = [
    ("setup-twist",
     re.compile(r"\b(?:isn't|is not|aren't|are not|wasn't|was not)\s+(?:just\s+|only\s+|really\s+)?(?:about\s+)?[^.!?]{1,60}[.;]\s+(?:it's|it is|they're|they are|this is|that's|it was)\b", re.I),
     "set-up and twist ('isn't X. It's Y'): say Y plainly", None),
    ("not-just-but",
     re.compile(r"\bnot (?:just|only|merely|simply)\b[^.?!]{1,60}\bbut\b", re.I),
     "'not just X, but Y' contrast: say Y plainly", None),
    ("self-answer",
     re.compile(r"(?:^|[.!]\s+)(?:the\s+)?(?:result|problem|solution|catch|answer|truth|kicker|best part|difference|secret|reason|outcome|twist|upshot|bottom line)\?\s+\S", re.I),
     "self-answered question ('The result? ...'): state it as a sentence", None),
    ("colon-reveal",
     re.compile(r"\b(?:here's the thing|here's why|here's what|the truth is|the reality is|spoiler|plot twist|the kicker)\s*[:—-]", re.I),
     "colon reveal ('Here's the thing: ...'): start with the point", None),
    ("stock-opener",
     re.compile(r"\b(?:i hope (?:this|my|the) (?:email|message|note) finds you|hope you(?:'re| are) (?:doing )?well|i wanted to reach out|i'm reaching out (?:because|to)|i'll be honest|let me be honest|i came across your profile|quick question for you|i know you're busy|in today's (?:fast[- ]paced|digital|competitive|ever[- ]changing))", re.I),
     "stock opener: open with their world instead", None),
    ("inflated-stakes",
     re.compile(r"\b(?:game[- ]?changer|game[- ]?changing|unlock (?:your|the|their) (?:full )?(?:potential|growth)|take (?:it|your \w+|things) to the next level|supercharge|revolutioni[sz]e|skyrocket|10x your|transform your business|cutting[- ]edge|best[- ]in[- ]class|world[- ]class|seamless(?:ly)? integrat|delve into|navigat\w+ the complexit|in the ever[- ]evolving)\b", re.I),
     "inflated stakes: name the specific change and its size", None),
    ("mirror-flattery",
     re.compile(r"\b(?:your (?:impressive|amazing|incredible|inspiring) (?:journey|career|work|background|profile)|i was (?:blown away|really impressed|so impressed) by)\b", re.I),
     "mirror flattery: use a specific observation or nothing", None),
    ("negation-list",
     re.compile(r"\bno [\w' -]{1,25}[.,]\s+no [\w' -]{1,25}[.,]\s+(?:and )?no [\w' -]{1,25}", re.I),
     "rhythmic 'No X. No Y. No Z.' list: one plain sentence instead", None),
]

SPAM_PHRASES = re.compile(
    r"\b(?:act now|limited time|100% free|risk[- ]free|click here|buy now|order now|"
    r"guaranteed?|no obligation|once in a lifetime|urgent(?:ly)?|winner|cash bonus|"
    r"double your|earn \$|make money|special promotion|exclusive deal|don't miss out|"
    r"last chance|free gift|no strings attached)\b", re.I)

OPT_OUT = re.compile(
    r"(?:unsubscribe|opt[- ]?out|no thanks|not interested|not relevant|won't (?:email|contact|reach out|write|follow up)|"
    r"will not (?:email|contact)|stop (?:emailing|reaching out|messaging|contacting)|remove you|take you off|"
    r"don't want (?:to hear|these|more)|let me know (?:and|if) (?:i'll|i will) (?:stop|not)|reply ['\"]?(?:no|stop|remove)\b)",
    re.I)

FALSE_STOP_PROMISE = re.compile(
    r"\b(?:if i don't hear back|if i do not hear back|unless i hear back|no reply means|"
    r"i'll assume (?:you're|you are|it's|this is) not|i'll take that as a no|this is my last (?:email|note|message))",
    re.I)

URL = re.compile(r"(?:https?://|www\.)\S+|\b[\w-]+\.(?:com|io|co|ai|net|org|app)(?:/\S*)?\b", re.I)
MERGE_BROKEN = re.compile(r"\{\{?\s*[\w .-]+\s*\}?\}|%[A-Z_]+%|\[\[[\w .-]+\]\]")
PLACEHOLDER = re.compile(r"\[[^\]\n]{2,60}\]")
ASK_PHRASES = re.compile(
    r"\b(?:let me know|would you be (?:open|up for|against|opposed)|are you (?:open|free|available)|"
    r"does \w+day|do you have (?:time|\d+ minutes)|can we (?:find|set up|book|grab)|could we|"
    r"book (?:a|some) time|grab (?:a|some) time|my calendar|calendly|worth a (?:chat|call|conversation)|"
    r"hop on a (?:call|quick call)|schedule a (?:call|demo|meeting)|happy to (?:send|share|show))\b", re.I)
PASSIVE_ASK = re.compile(
    r"\b(?:worth a (?:quick )?(?:chat|call|conversation)|if you(?:'re| are) (?:interested|open to it|free)|"
    r"i'd love to|i was hoping (?:to|we could)|is this worth exploring|would it make sense to|"
    r"would you be open to)\b", re.I)
EM_DASH = re.compile(r"—|–| -- ")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]")
CAPS_WORD = re.compile(r"\b[A-Z]{4,}\b")
COMMON_ACRONYMS = {"SAAS", "CRM", "HTML", "HTTP", "HTTPS", "GDPR", "HIPAA", "ASAP", "API",
                   "B2B", "B2C", "SMB", "ROI", "KPI", "KPIS", "EMEA", "APAC", "USA", "NYC",
                   "CEO", "CFO", "CTO", "COO", "CMO", "CRO", "VPS", "AWS", "SOC2", "PECR",
                   "CASL", "SPAM", "TCPA", "SDRS", "SLAS", "SAML", "OKRS", "HRIS", "ATS"}
SELF_WORDS = re.compile(r"\b(?:i|i'm|i've|i'd|i'll|me|my|we|we're|we've|we'd|we'll|us|our|ours)\b", re.I)
YOU_WORDS = re.compile(r"\b(?:you|you're|you've|you'd|you'll|your|yours)\b", re.I)
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*")
SIGNOFF = re.compile(r"^(?:thanks|thank you|best|regards|cheers|warm(?:est)? regards|kind regards|sincerely)[,!.]?\s*$", re.I)


# ------------------------------------------------------------------ parsing --

class Touch:
    def __init__(self, index, label, start_line):
        self.index = index
        self.label = label
        self.start_line = start_line
        self.subject = None          # (line_no, text)
        self.lines = []              # [(line_no, text)] body copy only

    def body_text(self):
        return "\n".join(t for _, t in self.lines)


def split_touches(raw_lines):
    touches = []
    current = None

    def new_touch(label, line_no):
        t = Touch(len(touches) + 1, label, line_no)
        touches.append(t)
        return t

    for i, raw in enumerate(raw_lines, start=1):
        line = raw.rstrip("\n")
        stripped = line.strip()
        if stripped.startswith(">"):
            stripped = stripped.lstrip(">").strip()
        if re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", stripped):
            current = None
            continue
        if stripped.startswith("#"):
            current = new_touch(stripped.lstrip("#").strip() or "touch", i)
            continue
        m = re.match(r"(?i)^\**subject\**\s*:\s*(.*)$", stripped)
        if m:
            if current is None or current.lines or current.subject:
                current = new_touch("touch", i)
            current.subject = (i, m.group(1).strip())
            continue
        if not stripped:
            continue
        if current is None:
            current = new_touch("touch", i)
        current.lines.append((i, stripped))
    return [t for t in touches if t.lines or t.subject]


# ------------------------------------------------------------------- checks --

def lint(text, opts):
    findings = []

    def add(line, sev, code, msg, touch=None):
        findings.append({"line": line, "severity": sev, "code": code,
                         "touch": touch.index if touch else None, "message": msg})

    touches = split_touches(text.splitlines())
    if not touches:
        add(1, "error", "empty", "no copy found in the file")
        return findings, touches

    n = len(touches)
    for t in touches:
        is_first = t.index == 1
        is_email = opts.channel == "email"
        body_lines = [(ln, s) for ln, s in t.lines if not SIGNOFF.match(s)]
        body = "\n".join(s for _, s in body_lines)
        words = len(WORD.findall(body))
        first_line = body_lines[0][0] if body_lines else t.start_line
        limit = opts.max_words if is_first else opts.max_followup_words

        # length
        if words > limit:
            add(first_line, "warn", "length",
                f"{words} words (limit {limit} for {'touch 1' if is_first else 'a follow-up'}); cut to one phone screen", t)
        else:
            add(first_line, "info", "length", f"{words} words", t)

        # asks
        q_lines = [(ln, s) for ln, s in body_lines if "?" in s]
        q_count = sum(s.count("?") for _, s in body_lines)
        ask_hits = [(ln, s) for ln, s in body_lines if ASK_PHRASES.search(s)]
        asks = q_count + sum(1 for ln, s in ask_hits if "?" not in s)
        if asks == 0 and is_first:
            add(first_line, "warn", "no-ask", "no question or clear ask found; end on one direct ask", t)
        elif asks > 1:
            where = (q_lines or ask_hits)[-1][0]
            add(where, "warn", "asks",
                f"{asks} questions or asks; keep one (self-answered questions count too)", t)

        # links
        link_lines = [(ln, s) for ln, s in body_lines if URL.search(s)]
        link_count = sum(len(URL.findall(s)) for _, s in body_lines)
        if is_email and is_first and link_count and not opts.warm:
            add(link_lines[0][0], "error" if opts.cold else "warn", "link-touch1",
                "link in cold touch 1; links and tracking hurt placement and read as marketing - move it to a later touch", t)
        elif link_count > 1:
            add(link_lines[1][0], "warn", "links", f"{link_count} links; keep at most one", t)

        # subject
        if t.subject:
            sl, stext = t.subject
            if is_first and re.match(r"(?i)^(re|fwd?)\s*:", stext):
                add(sl, "error", "fake-reply", "subject starts with Re:/Fwd: on a first touch; that is deceptive", t)
            if len(stext) > 50:
                add(sl, "warn", "subject-length", f"subject is {len(stext)} characters; aim for under ~40", t)
            if "!" in stext or CAPS_WORD.search(stext) and not all(w in COMMON_ACRONYMS for w in CAPS_WORD.findall(stext)):
                add(sl, "warn", "subject-shouty", "exclamation mark or capitals in the subject", t)
        elif is_email and is_first and opts.cold:
            add(t.start_line, "info", "no-subject", "no 'Subject:' line found for touch 1", t)

        # per-line pattern checks (subject included)
        all_lines = ([t.subject] if t.subject else []) + body_lines
        for ln, s in all_lines:
            for code, rx, msg, guard in AI_TELLS:
                if rx.search(s) and (guard is None or guard(s)):
                    add(ln, "warn", "ai-tell:" + code, msg, t)
            m = PASSIVE_ASK.search(s)
            if m:
                add(ln, "warn", "passive-ask", f"tentative wording '{m.group(0)}'; make the ask direct and specific", t)
            if EM_DASH.search(s):
                add(ln, "warn", "ai-tell:dash", "long dash used as punctuation; use a comma or full stop", t)
            for m in SPAM_PHRASES.finditer(s):
                add(ln, "warn", "spam-phrase", f"spam-filter style phrase '{m.group(0)}'", t)
            caps = [w for w in CAPS_WORD.findall(s) if w not in COMMON_ACRONYMS]
            if caps:
                add(ln, "warn", "caps", f"capitalised word(s) {', '.join(caps[:3])}; reads as shouting", t)
            if s.count("!") > 1 or "!!" in s:
                add(ln, "warn", "exclaim", "more than one exclamation mark", t)
            if EMOJI.search(s):
                add(ln, "warn", "emoji", "emoji in a cold message", t)
            if re.search(r"\*\*[^*]+\*\*|__[^_]+__", s):
                add(ln, "warn", "bold", "bold text; plain text only in cold email", t)
            if "$$" in s or re.search(r"\${2,}|€{2,}|£{2,}", s):
                add(ln, "warn", "money-symbols", "repeated currency symbols", t)
            if MERGE_BROKEN.search(s):
                add(ln, "error", "merge-field", f"merge field '{MERGE_BROKEN.search(s).group(0)}' - check it resolves for every row, with a fallback", t)
            elif PLACEHOLDER.search(s):
                add(ln, "info", "placeholder", f"placeholder {PLACEHOLDER.search(s).group(0)} must be filled with a true fact", t)
            if FALSE_STOP_PROMISE.search(s) and t.index < n:
                add(ln, "error", "false-stop",
                    "promises to stop or calls this the last note, but more touches follow; only promise to stop on an explicit reply", t)

        # self-focus
        copy = "\n".join(s for _, s in body_lines if not OPT_OUT.search(s))
        selfc = len(SELF_WORDS.findall(copy))
        youc = len(YOU_WORDS.findall(copy))
        if words >= 25 and selfc > youc + 1:
            add(first_line, "warn", "self-focus", f"I/we/our {selfc} times vs you/your {youc}; make it about them", t)

        # opt-out (cold email only)
        if is_email and opts.cold and not opts.warm:
            if not OPT_OUT.search(body):
                last = body_lines[-1][0] if body_lines else t.start_line
                add(last, "error", "no-opt-out",
                    "no opt-out line in a cold email (e.g. \"Reply 'no thanks' and I won't email again\"); see email-deliverability", t)

    if opts.channel == "email" and n > 6:
        add(touches[6].start_line, "warn", "too-many-touches",
            f"{n} touches; cold sequences rarely earn more than ~4 emails before a fresh list")
    return findings, touches


# --------------------------------------------------------------------- main --

def main(argv=None):
    p = argparse.ArgumentParser(
        prog="sequence_lint.py",
        description=("Lint a cold email, DM or sequence saved as a text or markdown file. "
                     "Separate touches with a markdown heading (e.g. '## Email 2 - day 3'), "
                     "a '---' line, or a new 'Subject:' line. Prints 'file:line: severity "
                     "code: message' for each finding. Reads the file only; sends nothing."),
        epilog=("Examples:\n"
                "  python3 sequence_lint.py sequence.md\n"
                "  python3 sequence_lint.py dm.txt --channel linkedin\n"
                "  python3 sequence_lint.py reply.txt --warm --json\n"),
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", help="path to the draft or sequence (.txt or .md); use - for stdin")
    p.add_argument("--channel", choices=["email", "linkedin", "sms"], default="email",
                   help="email (default) checks subject, links and opt-out; linkedin/sms skip those")
    p.add_argument("--warm", action="store_true",
                   help="not cold: a reply, an inbound follow-up or a warm intro (skips opt-out and touch-1 link checks)")
    p.add_argument("--max-words", type=int, default=100, help="word limit for touch 1 (default 100)")
    p.add_argument("--max-followup-words", type=int, default=60,
                   help="word limit for each later touch (default 60)")
    p.add_argument("--show-info", action="store_true", help="also print info lines (word counts, placeholders)")
    p.add_argument("--json", action="store_true", help="print findings as JSON")
    p.add_argument("--strict", action="store_true", help="exit 1 on warnings as well as errors")
    opts = p.parse_args(argv)
    opts.cold = not opts.warm

    if opts.file == "-":
        text, name = sys.stdin.read(), "<stdin>"
    else:
        try:
            with open(opts.file, encoding="utf-8") as fh:
                text = fh.read()
        except OSError as e:
            print(f"sequence_lint: cannot read {opts.file}: {e}", file=sys.stderr)
            return 2
        name = opts.file

    findings, touches = lint(text, opts)
    findings.sort(key=lambda f: (f["line"], {"error": 0, "warn": 1, "info": 2}[f["severity"]]))
    errors = sum(f["severity"] == "error" for f in findings)
    warns = sum(f["severity"] == "warn" for f in findings)

    if opts.json:
        print(json.dumps({"file": name, "touches": len(touches), "errors": errors,
                          "warnings": warns, "findings": findings}, indent=2))
    else:
        for f in findings:
            if f["severity"] == "info" and not opts.show_info:
                continue
            tag = f" [touch {f['touch']}]" if f["touch"] else ""
            print(f"{name}:{f['line']}: {f['severity']} {f['code']}{tag}: {f['message']}")
        print(f"-- {len(touches)} touch(es), {errors} error(s), {warns} warning(s). "
              "Patterns are prompts for a human read, not verdicts.")
    return 1 if errors or (opts.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
