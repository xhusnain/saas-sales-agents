---
name: email-deliverability
description: 'Use whenever the user sets up or troubleshoots sending cold email: domains and inboxes, warm-up, daily limits, SPF/DKIM/DMARC or DNS records, Gmail, Yahoo or Outlook rules, landing in spam, bounces, burned domains, ''nobody replies at all'', list verification, or whether cold email is legal (CAN-SPAM, GDPR, PECR, CASL, opt-outs). Answers are checked against official sources. Use even for one DNS question. For the email''s words, see cold-email.'
---

# Email deliverability

This skill makes sure a cold email reaches the inbox and that sending it is lawful. It
plans the sending setup (domains, inboxes, warm-up, volume), checks authentication,
holds the setup to the published Gmail, Yahoo and Outlook.com sender rules, cleans the
list before upload, runs a launch checklist, and watches the numbers with stop lines
agreed before launch. When something breaks it diagnoses from evidence: enough data
first, bounces sorted by SMTP code, then a control test. Copy decides whether a
message gets answered; infrastructure and the list decide whether it is seen at all.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## Rules that are never broken

1. **Never cold-send from the company's main domain.** A reputation hit there reaches
   invoices, support and customer replies. Use separate sending domains.
2. **Every sending domain has SPF, DKIM and DMARC that pass and align** with the From
   domain before the first cold email.
3. **No cold sends from a new inbox for at least 2 weeks** of warm-up. Volume rises
   gradually. Scale by adding inboxes, never by raising one inbox's cap.
4. **Verify every address before upload.** Keep "valid" only; treat catch-all as risky.
5. **Stop lines are written down before launch** and obeyed: over 5% bounces, the
   campaign stops first and is diagnosed second.
6. **Every email has a working opt-out and the sender's real identity,** and opt-outs are
   honoured across every campaign the same day.
7. **No verdict without enough data** (floors in `references/diagnosis.md`). Below the
   floor, the honest answer is "not enough data yet".

Claude plans, checks and drafts. It never buys domains, changes DNS, starts or pauses
campaigns, or cancels mailboxes itself: it gives the user the exact steps and waits.

## How to use this skill

1. **Collect inputs.** Take what `.agents/sales-context.md` and the user's message already
   give; ask once for the rest:
   - Goal: new leads per day or month, and emails per lead in the sequence.
   - Current setup: sending domains and their age, inbox provider (Google, Microsoft,
     reseller), sending tool, warm-up status. "Nothing yet" is a valid answer.
   - Where recipients are (countries) and who they are (companies, sole traders).
   - The list: source, size, date pulled, verification done.
   - For a problem: sends, bounces (with the bounce messages if possible), replies and
     complaints per sending domain over the last 1-4 weeks.
2. **Pick the job:**

| User says | Job | Go to |
|---|---|---|
| "Set up cold email", "how many domains/inboxes" | Plan the setup | Sections 1-3, `scripts/capacity.py` |
| "Check my DNS / SPF / DMARC" | Authentication check | Section 3, `scripts/check_auth.py` |
| "Do we meet the Gmail/Yahoo/Outlook rules?" | Provider rules | Section 4 |
| "Ready to launch?" | Go / no-go | Section 7 checklist |
| "Bounces spiking", "landing in spam", "is the domain burned", "nobody replies" | Diagnose | Section 8, `references/diagnosis.md`, `scripts/classify_bounces.py` |
| "Is this legal / GDPR / CAN-SPAM?" | Compliance | `references/compliance.md` |
| "Is variant B better?" | Test sizing | `scripts/sample_size.py` |

3. **Run the scripts when they apply** (Python 3, standard library). If Claude cannot run
   them, it does the same arithmetic by hand and shows the working.
4. **Output** in the format at the end. Verdict first, then the plan, then what to watch.

## 1. How the inbox decision is made

Mailbox providers weigh five inputs. Fix them in this order, because the first ones
count for most:

| Input | What it is | Where it is handled |
|---|---|---|
| Reputation | History of the sending domain and IP | Sections 2, 8 |
| Authentication | SPF, DKIM, DMARC, aligned | Section 3 |
| Engagement | Replies, "not spam" rescues, complaints, deletes | Sections 5, 8; copy in `cold-email` |
| Volume pattern | Steady, gradual, per-inbox limits | Section 2 |
| Content | Plain text, few links, no tricks | Section 5 |

Single "spam words" matter far less than the first four. Word lists that ban ordinary
words ("new", "today") make copy stilted and give false comfort.

## 2. Sending setup

**Domains.**
- Buy several secondary domains that plainly belong to the brand (brand plus a short
  prefix or suffix). `.com` first; avoid TLDs with a spam history.
- Point each one's website at the main site with a 301 redirect, so a curious prospect
  lands somewhere real.
- A burned domain is replaced, not repaired. Buy capacity about a month before you need
  it: setup takes days, warm-up 2-4 weeks, and a domain cannot be judged fairly until
  it is about 30 days old.

**Inboxes.**
- 2-3 inboxes per domain; start at 2 (Margaret, Sell Better, uses up to 3).
- Each inbox is a real person's name with a monitored reply path, never an alias
  of another inbox and never `sales@` or `info@`.
- Plain-text signature: name, title, company, postal address.
- A mixed fleet (some Google, some Microsoft) means one provider's problem does not stop
  everything. Compare reply and bounce rates by provider monthly.

**Warm-up and ramp.** Warm-up means automated sends between real inboxes that are
opened, replied to and rescued from spam. It starts the day an inbox exists.

| Week | Cold sends per inbox per day |
|---|---|
| 1-2 | 0 (warm-up only) |
| 3 | about a quarter of the cap |
| 4 | about half |
| 5 | about three quarters |
| 6 | full cap |

A sudden jump in volume is itself a spam signal. Keep a light warm-up running on live
inboxes (some operators switch it off; see the disagreements table). Skipping warm-up
burns the setup within 2-3 months and forces a restart (Sell Better guests).

**Daily caps.** About 30 cold sends per inbox per day for Google and Microsoft inboxes;
200 a day from one inbox lands in spam (Margaret, Sell Better). Cheap reseller SMTP
inboxes are usually run lower, around 15 (general practice). Count capacity per inbox,
never as a flat figure per domain. Follow-ups count as sends.

**Capacity formula** (run `scripts/capacity.py`):

```
daily sends   = new leads per day x emails per lead      (or monthly sends / sending days)
inboxes       = ceil(daily sends / per-inbox cap)
domains       = ceil(inboxes / inboxes per domain)
reserve       = ceil(domains x reserve share)            warmed and ready, not sending
total         = domains + reserve
```

Reserve share: operators keep anything from 10-20% spare domains to about 50% of the
goal. Default 25%; go higher when the list is risky or the cost of a pause is high.
Express shortfalls in emails per day ("we are 180 a day short"), with the domain count
as the footnote.

**Schedule.** Weekdays, the recipient's business hours and time zone, a gap of several
minutes between sends from one inbox, rotation across inboxes switched on.

## 3. Authentication

| Record | Where it lives | What it does | Healthy looks like |
|---|---|---|---|
| SPF | TXT at the domain | Lists servers allowed to send for it | Exactly one `v=spf1` record, ends `~all` or `-all`, 10 DNS lookups or fewer |
| DKIM | TXT or CNAME at `<selector>._domainkey.<domain>` | Signs each message so receivers can check it is unaltered | A key at your provider's selector; 2048-bit where possible (Google needs 1024 or more) |
| DMARC | TXT at `_dmarc.<domain>` | Tells receivers what to do when SPF/DKIM fail to align, and sends reports | `v=DMARC1; p=none; rua=mailto:...` at launch, tightened later |
| MX | MX at the domain | Where the domain receives mail | Present, so replies and bounces arrive |

**Check it:** `python3 scripts/check_auth.py yourdomain.com` (read-only `dig` lookups), or
by hand: `dig +short TXT yourdomain.com`, `dig +short TXT _dmarc.yourdomain.com`,
`dig +short CNAME selector1._domainkey.yourdomain.com`.

**The DKIM selector trap.** There is no single selector. Google Workspace usually uses
`google`, Microsoft 365 publishes CNAMEs at `selector1` and `selector2`, sending tools use
their own. A check that only looks at `default`, or only for TXT, reports working DKIM as
missing. The final proof is the `s=` and `d=` in the DKIM-Signature header of a message
you sent.

**Common mistakes.** Two SPF records on one domain (both fail). Too many `include:`s (over
10 lookups fails). DMARC jumped straight to `reject`. From domain not matching the DKIM
`d=` or SPF domain ("everything passes but DMARC fails" is nearly always alignment). Link
tracking on a shared domain instead of your own custom tracking domain.

**DMARC progression.** `p=none` with reports at launch; `quarantine` after about two weeks
of clean reports; `reject` only after 30 or more days of clean reports and once every
legitimate sender of that domain is aligned.

## 4. Gmail, Yahoo and Outlook.com sender rules

Checked against each provider's own page on 3 December 2026 (links in
`references/compliance.md`, Sources). These rules change: re-check before relying on them.

| Requirement | Gmail (personal accounts) | Yahoo | Outlook.com (consumer) |
|---|---|---|---|
| Who counts as bulk | About 5,000+ messages in 24 hours to personal Gmail accounts, counted across the primary domain; status never expires | No number published | Domains sending over 5,000 emails a day to outlook.com, hotmail.com, live.com |
| All senders | SPF **or** DKIM; valid forward and reverse DNS; TLS; spam rate below 0.3% | SPF or DKIM; valid forward and reverse DNS; spam rate below 0.3% | (rules stated for high-volume senders) |
| Bulk: authentication | SPF **and** DKIM; DMARC published, `p=none` accepted | SPF and DKIM; DMARC at least `p=none`, and it must pass | SPF pass, DKIM pass, DMARC at least `p=none` |
| Bulk: alignment | From domain aligned with SPF or DKIM domain | Relaxed alignment accepted | Aligned with SPF or DKIM (both preferred) |
| Bulk: unsubscribe | Marketing and subscribed mail: one-click (RFC 8058) plus a visible link in the body; honour within 48 hours | One-click list-unsubscribe header plus a visible link; honour within 2 days | Recommended: a working unsubscribe link |
| Spam-rate line | Keep below 0.1%; never reach 0.3% | Below 0.3% | Not stated as a number |
| Enforcement | Since February 2024; stepped up from November 2025 with temporary and permanent rejections | Since February 2024 | Junk folder from 5 May 2025; rejection (550 5.7.515) announced for a later date |

**What it means for a cold programme.** Thresholds are counted per domain, so many small
sending domains often sit under them. Meet the bulk rules anyway: full authentication
costs nothing, rejections are now real, and the spam-rate line applies to every sender.
A cold sales email is promotional by nature, so the safe reading is that the
unsubscribe rule applies once you are over the threshold. Add the one-click header if
your sending tool supports it, and always keep the plain opt-out line.

## 5. Content and tracking choices

- **Plain text.** No images or logo in the signature, no attachments, zero links in email
  1 and at most one later. No link shorteners.
- **Open tracking off.** Apple Mail Privacy Protection (since 2021) and image proxies open
  messages automatically, so open rates are inflated and meaningless. The tracking
  pixel adds HTML and a third-party domain that can hurt placement. Judge health on
  replies, bounces, complaints and placement tests instead.
- **Click tracking** only if you need it, and then on your own custom tracking domain.
- **Variation.** Identical bodies at volume can be fingerprinted. Light, natural variation
  of greetings and connecting phrases is common practice. Every combination must read
  as a correct sentence. Never vary names, numbers or facts.
- Never fake "Re:" or "Fwd:", never disguise the sender. Copy rules live in `cold-email`.

## 6. The list: verification, catch-all and suppression

| Verifier result | Action |
|---|---|
| Valid | Send |
| Invalid | Remove; flag the data source if it produces many |
| Catch-all (accept-all domain) | The server accepts everything, so the mailbox cannot be confirmed. Drop it, run a dedicated catch-all check, or send in a small separate campaign from low-risk inboxes and watch bounces |
| Unknown | Treat as risky: same as catch-all |
| Role address (`info@`, `sales@`) | Remove for cold outreach. This is a different problem from catch-all |
| Disposable or known trap | Remove |

- Re-verify any list older than about 30 days. Contact data goes stale at about 30% a
  year (Sell Better guests).
- Cap contacts per company (about 3) so one company's filter does not see a burst.
- Load a master suppression list before every upload: unsubscribes, past hard bounces,
  "not interested" replies, customers, open opportunities, competitors, partners, and
  anyone contacted in the last few weeks.
- Record where and when each contact was found (needed for GDPR requests; see
  `references/compliance.md`).

## 7. Launch checklist (go / no-go)

- [ ] **Sender:** real name, sending domain redirects to the main site, monitored reply path,
      plain signature with postal address.
- [ ] **Auth:** SPF, DKIM, DMARC pass and align on every sending domain (`check_auth.py`).
- [ ] **Warm-up:** 2+ weeks done; first week of sends at the ramp level, not the cap.
- [ ] **Placement:** seed test to Gmail and Outlook lands in the inbox; no blocklist listing.
- [ ] **List:** verified, deduplicated, catch-all and role addresses handled, suppression list
      applied, every merge field filled (rows missing a required field are removed).
- [ ] **Compliance:** opt-out line and postal address in every email; recipients' countries
      checked against `references/compliance.md`; source recorded per contact.
- [ ] **Copy:** previewed on 5 real rows, no unresolved variables, no images or attachments.
- [ ] **Settings:** per-inbox cap, recipient time zone, weekdays only, pause on reply and on
      bounce, unsubscribes suppressed across all campaigns, open tracking off.
- [ ] **Stop lines** from section 8 written down and agreed.
- [ ] **Day-1 check** booked for 2-4 hours after launch: sends match the plan, bounces under
      5%, no errors.

## 8. Monitoring and stop lines

| Metric | Healthy | Watch | Stop and act | Source |
|---|---|---|---|---|
| Hard-bounce rate (50+ sends) | under 2% | 2-3% | over 3%: pause, re-verify; over 5%: stop campaign | Margaret (Sell Better): under 3%, 5% at most, ~7% broken. Tighter bands: general practice |
| Spam-complaint rate (Postmaster) | under 0.1% | 0.1-0.3% | 0.3% or more | Google, Yahoo (official) |
| Reply rate (200+ sends per domain) | 1.5-3% is a common range | under 1% | under 1% with clean bounces: placement test, then control test | Margaret (Sell Better) for the range; floors: general practice |
| Unsubscribe or hostile replies | low and steady | rising | a sharp rise: pause and review list and copy | General practice |
| Seed placement (inbox share) | most seeds in the inbox | some in spam | most in spam: pull those inboxes | General practice |
| Blocklist | none | minor list | domain blocklist (e.g. Spamhaus DBL): retire the domain | General practice |

**Where to look:** Google Postmaster Tools (spam rate, compliance status; its old domain
and IP reputation dashboards are being retired), Microsoft SNDS (IP data for
Outlook.com), DMARC aggregate reports, a seed placement test monthly and after any
change, blocklist lookups weekly, and your sending tool's per-domain numbers.

**Operating rhythm (general practice).** Monday: 15-minute health check per domain.
Weekly: bounce sort and suppression update. Fortnightly: retire, promote reserve,
reorder. Monthly: placement test, provider comparison. Re-measure a fix only after 7
days and 200 sends; reputation moves slowly.

Diagnosis (floors, bounce groups, control test, "nobody replies" triage, incident
playbooks): `references/diagnosis.md`.

## 9. Tools by job (vendor-neutral)

Examples only, not endorsements; compare on the listed criteria.

| Job | Examples | Compare on |
|---|---|---|
| Inbox provider | Google Workspace, Microsoft 365, reseller inbox providers | Reputation, cost per inbox, admin control |
| Sending / sequencing tool | Instantly, Smartlead, lemlist, Apollo, Outreach, Salesloft | Inbox rotation, warm-up, per-inbox caps, reply inbox, unsubscribe header support, API |
| Email verifier | ZeroBounce, NeverBounce, Kickbox, MillionVerifier | Accuracy, catch-all handling, price per 1,000 |
| Placement test | GlockApps, mail-tester, the sending tool's own tests | Gmail and Outlook seeds, frequency |
| DNS and blocklist lookup | `dig`, MXToolbox, Spamhaus lookup | Free, quick |
| DMARC reports | dmarcian, Valimail, Postmark DMARC digests | Readable reports, free tier |
| Provider dashboards | Google Postmaster Tools, Microsoft SNDS, Yahoo feedback loop | Free, official |

## Where the experts disagree

| Question | Positions | Default here |
|---|---|---|
| Inboxes per domain | Margaret (Sell Better): up to 3. Some operators: 2 at most | 2 to start, 3 once a domain is proven |
| Warm-up on live inboxes | Some switch it off to give the daily budget to prospects; many keep a light warm-up running | Keep a light warm-up on |
| Bounce stop line | Margaret: under 3%, 5% max. Some operators pause at 2% | Watch at 2%, pause at 3%, stop at 5% |
| Reserve size | 10-20% spare domains vs about 50% of goal | 25%, higher for risky lists |

## Output format

- **Verdict** in one line ("Not ready to launch: no DMARC on 2 of 4 domains", "Insufficient
  data: 120 sends, judge after 200").
- **Numbers and working** (capacity plan, bounce groups, auth results), each labelled with
  its source or `[ASSUMED]`.
- **Actions in order**, each with who does it and the exact step (DNS record text, setting
  to change). Nothing Claude would do itself that spends, sends or deletes.
- **What to watch** and the stop lines.
- **Compliance flags** for the recipients' countries, with the "not legal advice" note.

## Reference files and scripts

- `references/diagnosis.md` - data floors, bounce groups by SMTP code, per-domain verdicts,
  the control test, "nobody replies" triage, incident playbooks. Read for any problem.
- `references/compliance.md` - CAN-SPAM, GDPR and PECR, consent countries, CASL, call rules,
  one-click unsubscribe, opt-out wording, source records, with official sources.
- `references/worked-example.md` - a complete setup-and-rescue answer.
- `scripts/capacity.py` - target volume to inboxes, domains, reserve and ramp.
- `scripts/check_auth.py` - SPF, DMARC, DKIM (many selectors, TXT and CNAME) and MX via `dig`.
- `scripts/classify_bounces.py` - bounce CSV to groups and per-domain verdicts.
- `scripts/sample_size.py` - sends per variant needed to compare two reply rates.

## Related playbooks

- `cold-email` - once mail is landing, for the words, the sequence and review of a draft.
- `reply-handling` - for sorting and answering replies, including unsubscribes and
  out-of-office.
- `offer-and-icp` - when diagnosis shows the list or offer is wrong, not the inboxes.
- `prospect-research` - for building and sourcing the list (and recording sources).
- `pipeline-and-metrics` - for reply-to-meeting conversion and testing outbound over time.

## Learned from

- Margaret (Woodpecker), on Sell Better (Daily Sales Show): mailboxes per domain, sends
  per mailbox, bounce and reply benchmarks.
- Sell Better guests: warm-up and backups, contact-data decay.
- General industry practice for the rest, with provider and legal facts checked on the
  official sources listed in `references/compliance.md`.
