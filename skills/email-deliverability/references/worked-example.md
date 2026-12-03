# Worked example: rescue and rebuild a founder's cold email

Invented scenario. All names and domains are fictional (`.example` is a reserved
domain ending that never exists on the internet).

## Input (what the user typed)

> I run a scheduling SaaS for clinics (Slotly). Two weeks ago I started cold emailing
> clinic managers from my own address, ana@slotly.example (Google Workspace, one inbox).
> Sent 1,850 emails in 10 working days, 3-step sequence. 140 bounces, 4 replies, and one
> clinic in Munich wrote back "where did you get my address?". The list is 2,400
> contacts I bought from a data vendor last spring: US, UK, Germany and a few in Canada.
> Open tracking says 61% opens so the copy must be fine. I want 1,500 new clinic
> managers a month. What do I do? Bounce export attached.

Attached bounce export, summarised by `classify_bounces.py`:

```
== slotly.example ==
  bounces 140 (classified 132), sends 1850, hard-bounce rate 6.4%
  groups: list 96, reputation 22, throttle 14, noise 8
  top codes: 5.1.1 x96, 5.7.1 x22, 4.7.28 x14, 5.2.2 x8
  VERDICT: STOP + list problem
```

`check_auth.py slotly.example`: SPF pass (`include:_spf.google.com ~all`, 1 lookup),
DMARC **fail** (no record), DKIM pass (`google` selector), MX Google.

## Output (what the skill returns)

**Verdict: stop all cold sending from slotly.example today.** The bounce rate is 6.4%,
over the 5% stop line, and you are sending from your main domain, so the damage can
reach your customer emails and invoices. The cause is mainly the list (73% of
classified bounces are "address does not exist"), not the copy. Separately, cold email
to your German contacts is very likely unlawful without consent, which is what the
Munich reply is telling you.

**What the numbers say**

| Evidence | Reading | Source |
|---|---|---|
| 118 hard bounces / 1,850 sends = 6.4% | Over the 5% stop line | Stop lines, SKILL.md section 8 |
| 96 of 132 classified bounces are 5.1.1 | The list is stale (bought last spring; about 30% of contact data goes stale in a year, per Sell Better guests) | `classify_bounces.py` |
| 22 bounces are 5.7.1 "likely unsolicited" | Gmail is starting to refuse you as spam: an early reputation warning | Diagnosis, bounce groups |
| 14 bounces are 4.7.28 | Sending faster than Gmail accepts from one inbox (185 a day from one inbox, against a cap of about 30) | Daily caps, SKILL.md section 2 |
| No DMARC record | Fails the Gmail, Yahoo and Outlook.com bulk-sender rule | `check_auth.py`, SKILL.md section 4 |
| 4 replies on 1,850 sends (0.2%) | Not judged yet: delivery is broken, so the reply rate says nothing about the copy | Triage order, diagnosis section 4 |
| "61% opens" | Ignored. Apple Mail Privacy Protection and image proxies open mail automatically | SKILL.md section 5 |

**Do now (today)**
1. Pause every campaign sending from slotly.example. You press pause in your sending
   tool; nothing here does it for you.
2. Add a DMARC record to protect the main domain (it still sends your normal mail):
   `_dmarc.slotly.example  TXT  "v=DMARC1; p=none; rua=mailto:dmarc@slotly.example"`.
3. Suppress every bounced address, the 4 repliers' choices, and the Munich contact.
   Reply to Munich: say where the address came from (the vendor's name and date),
   confirm you have deleted it, and do not email again.
4. Remove every German contact from the list. Germany's UWG section 7 treats
   advertising email without prior express consent as an unreasonable nuisance, for
   business recipients too. Do the same for any Austrian contacts.

**Rebuild (weeks 1-6)**

Capacity, from `capacity.py --new-leads 72 --steps 3` (1,500 leads a month / 21 sending
days = about 72 new leads a day; x 3 emails = 216 sends a day):

| Item | Number |
|---|---|
| Active inboxes (30 a day each) | 8 |
| Active domains (2 inboxes each) | 4 |
| Reserve domains (25%) | 1 |
| **Set up in total** | **5 domains, 10 inboxes** |
| Full-cap capacity | 240 sends a day |

Ramp: weeks 1-2 warm-up only; week 3 about 8 cold sends per inbox a day (64 for the
fleet); week 4 about 15 (120); week 5 about 22 (176); week 6 the full 30 (240). You will
not reach 1,500 new leads a month until about week 6, so plan the pipeline around that.

Setup steps for you:
- Buy 5 domains like `getslotly.example`, `tryslotly.example`; 301-redirect each to the
  main site. Two inboxes per domain under real names (ana@, ana.k@ or a teammate),
  plain-text signature with your postal address.
- On each domain: one SPF record, DKIM at your provider's selector, DMARC `p=none` with
  reports. Run `check_auth.py` on all five before warm-up starts.
- Warm-up on from day 1. Open tracking off. Click tracking off (no links in email 1).

**List, before any send**
- Re-verify all remaining contacts. Keep "valid"; put catch-all clinic domains in a
  small separate campaign or drop them; remove role addresses (`info@`, `reception@`).
- UK: keep clinics that are companies or LLPs; remove sole-trader practices unless they
  have consented (PECR treats them as individuals).
- Canada: keep only managers whose address the clinic itself publishes on its website,
  with a message about their role (CASL conspicuous publication); drop the rest.
- Record source and date for every contact; add a privacy-notice link for UK contacts.

**Compliance in every email:** your real name and company, postal address, and a plain
opt-out line ("If this isn't relevant, reply 'no thanks' and I won't email you again").
Remove "if I don't hear back I'll close your file" from email 2: the sequence keeps
sending after it, so it is a promise the automation breaks. Not legal advice; check your
own counsel, especially before emailing into other EU countries.

**Watch from week 3 (stop lines agreed now)**

| Metric | Stop and act |
|---|---|
| Hard bounces (50+ sends per domain) | Over 3% pause and re-verify; over 5% stop |
| Spam rate in Google Postmaster Tools | 0.3% or more: stop that domain |
| Reply rate (200+ sends per domain) | Under 1% with clean bounces: placement test, then control test |
| Seed placement test | Most seeds in spam: pull those inboxes |

**Then the copy.** Once two domains have 200+ clean sends each, judge replies. If delivery is
healthy and replies stay under 1%, take the email to `cold-email` review mode and check
the clinic-manager targeting with `offer-and-icp`.

`[ASSUMED]` 21 sending days a month, 30 sends per inbox a day, 25% reserve. Change any of
them and re-run `capacity.py`.
