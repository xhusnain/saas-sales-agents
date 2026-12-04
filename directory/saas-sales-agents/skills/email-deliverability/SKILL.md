---
name: email-deliverability
description: 'Use whenever the user sets up or troubleshoots sending cold email: domains and inboxes, warm-up, daily limits, SPF/DKIM/DMARC or DNS records, Gmail, Yahoo or Outlook rules, landing in spam, bounces, burned domains, ''nobody replies at all'', list verification, or whether cold email is legal (CAN-SPAM, GDPR, PECR, CASL, opt-outs). Answers are checked against official sources. Use even for one DNS question. For the email''s words, see cold-email.'
---

# Email deliverability

Gets cold email into the inbox, lawfully: setup (domains, inboxes, warm-up, volume),
authentication, provider sender rules, list cleaning, launch checklist, stop lines
agreed before launch, and diagnosis from evidence. Copy decides whether a message is
answered; infrastructure and list decide whether it is seen.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## Rules never broken
1. Never cold-send from the company's main domain; use separate sending domains.
2. SPF, DKIM and DMARC pass and align with the From domain before the first cold email.
3. At least 2 weeks of warm-up before cold sends; ramp gradually; scale by adding inboxes, never by raising one inbox's cap.
4. Verify every address before upload; keep "valid", treat catch-all as risky.
5. Stop lines written before launch and obeyed: over 5% bounces, stop first, diagnose second.
6. Working opt-out and real sender identity in every email; opt-outs honoured everywhere the same day.
7. No verdict below the data floors (section 8): say "not enough data yet".

Claude plans, checks and drafts; it never buys domains, changes DNS, starts or pauses campaigns or cancels mailboxes. It gives the exact steps and waits.

**Inputs** (context file first, then ask once): goal (new leads per day or month, emails per lead); setup (domains and age, inbox provider, sending tool, warm-up); recipient countries and type; the list (source, size, date, verification); for problems, sends, bounces with messages, replies and complaints per sending domain over 1-4 weeks. Do the arithmetic yourself and show it.

## 1. Setup
Inbox placement weighs, in order: reputation, authentication, engagement (replies, rescues, complaints), volume pattern, content. Single "spam words" matter far less.

- **Domains:** secondary domains plainly tied to the brand, `.com` first, 301-redirected to the main site. Burned domains are replaced, not repaired. Buy about a month ahead (warm-up 2-4 weeks; judge a domain only from ~30 days old).
- **Inboxes:** 2-3 per domain, start at 2 (Margaret, Sell Better, uses up to 3). Real person's name, monitored replies, never `sales@`/`info@`; plain signature with postal address. Mixing Google and Microsoft limits one provider's problem.
- **Warm-up and ramp:** warm-up from day one; cold sends per inbox per day: weeks 1-2 none, week 3 a quarter of the cap, week 4 half, week 5 three quarters, week 6 full. Keep a light warm-up on live inboxes. Skipping warm-up burns the setup in 2-3 months (Sell Better guests).
- **Caps:** ~30 cold sends per inbox per day on Google/Microsoft; 200 from one inbox lands in spam (Margaret); reseller SMTP inboxes ~15 (general practice). Follow-ups count.
- **Schedule:** weekdays, recipient's business hours, minutes apart per inbox, rotation on.

**Capacity maths** (defaults: cap 30, 2 inboxes/domain, 25% reserve, 21 sending days/month): daily sends = new leads/day x emails per lead; inboxes = round up (sends / cap); domains = round up (inboxes / per domain); reserve = round up (domains x 25%), warmed but idle. Example: 1,500 leads/month ≈ 72/day x 3 steps = 216 sends → 8 inboxes, 4 domains + 1 reserve = 5 domains, 10 inboxes, 240/day at full cap in week 6. Reserve ranges from 10-20% spare to ~50% of goal; go higher for risky lists. State shortfalls in emails per day.

## 2. Authentication (look up per domain)
| Record | Where | Good |
|---|---|---|
| SPF | TXT at domain | One `v=spf1`; ends `~all`/`-all` (never `+all`; `?all` protects nothing); ≤10 DNS lookups counting nested `include`, `a`, `mx`, `ptr`, `exists`, `redirect` |
| DKIM | TXT **and** CNAME at `<selector>._domainkey.<domain>` | Key at the provider's selector; 2048-bit where possible (Google needs 1024+) |
| DMARC | TXT at `_dmarc.<domain>` | One record, `v=DMARC1; p=none; rua=mailto:...` at launch |
| MX | MX at domain | Present, so replies and bounces arrive |

Selectors: Google `google`; Microsoft 365 CNAMEs at `selector1`/`selector2`; tools their own. A TXT-only check misses working DKIM; proof is `s=` and `d=` in a sent message's DKIM-Signature. Mistakes: two SPF or two DMARC records, over 10 lookups, DMARC straight to `reject`, misalignment ("all pass but DMARC fails"), tracking on a shared domain. DMARC: `none` → `quarantine` after ~2 clean weeks → `reject` after 30+ clean days with every sender aligned.

## 3. Provider rules (checked 3 Dec 2026; links in `references/compliance.md`)
- **Bulk:** Gmail ~5,000+/day to personal Gmail across the primary domain (permanent); Outlook.com over 5,000/day; Yahoo no number. Counted per domain.
- **All senders (Gmail, Yahoo):** SPF or DKIM, forward and reverse DNS, TLS (Gmail), spam rate under 0.3%.
- **Bulk:** SPF and DKIM, DMARC at least `p=none` (Yahoo: must pass), From aligned with SPF or DKIM; one-click unsubscribe (RFC 8058) plus visible link, honoured in 48 h (Gmail) / 2 days (Yahoo); Outlook recommends a working link.
- **Spam line:** Gmail keep under 0.1%, never 0.3%. **Enforcement:** Gmail and Yahoo since Feb 2024, Gmail rejections from Nov 2025; Outlook junk from 5 May 2025, rejection (550 5.7.515) announced.
Meet the bulk rules anyway; cold email is promotional, so add the one-click header if the tool supports it and always keep the plain opt-out line.

## 4. Content and list
- Plain text; no images or attachments; no link in email 1, at most one later; no shorteners. Open tracking off (Apple Mail Privacy Protection auto-opens; the pixel hurts placement). Click tracking only on your own domain. Light natural variation, never of names, numbers or facts. Never fake "Re:"/"Fwd:".
- Verifier: valid send; invalid remove (flag source); catch-all or unknown drop, check, or small separate campaign; role addresses and traps remove.
- Re-verify lists older than ~30 days (data decays ~30% a year, Sell Better guests); ~3 contacts per company; apply suppression (unsubscribes, bounces, "not interested", customers, open deals, competitors, partners, recent contacts); record source and date.

## 5. Launch checklist
- [ ] Real sender, redirecting domain, monitored replies, postal address
- [ ] Auth passes and aligns on every domain; 2+ weeks warm-up; first week at ramp level
- [ ] Seed test lands in Gmail and Outlook inboxes; no blocklist
- [ ] List verified, deduplicated, suppressed, merge fields filled; 5 real rows previewed
- [ ] Opt-out and address in every email; countries checked in `references/compliance.md`
- [ ] Per-inbox cap, time zone, weekdays, pause on reply/bounce, open tracking off
- [ ] Stop lines agreed; day-1 check 2-4 hours after launch

## 6. Stop lines
| Metric | Healthy | Stop and act |
|---|---|---|
| Hard bounces (50+ sends) | < 2% (watch 2-3%) | > 3% pause, re-verify; > 5% stop |
| Spam complaints | < 0.1% | 0.3%+ (Google, Yahoo) |
| Replies (200+ sends/domain) | 1.5-3% common | < 1% with clean bounces: placement, then control test |
| Seed placement | mostly inbox | mostly spam: pull those inboxes |
| Blocklist | none | domain list (Spamhaus DBL): retire domain |

Bounce and reply figures from Margaret (Sell Better: under 3%, 5% max, ~7% broken); tighter bands general practice; some operators pause at 2%. Watch Postmaster Tools, SNDS, DMARC reports, monthly seed tests, weekly blocklist lookups. Re-measure a fix after 7 days and 200 sends.

## 7. Bounce groups (by `x.y.z` code, else text; 5 permanent, 4 temporary)
| Group | Codes | Action |
|---|---|---|
| List | 5.1.1, 5.1.10, 5.2.1, 5.1.2, 5.4.4 | Keep domain; remove, re-verify, flag source |
| Auth | Gmail 5.7.27 SPF, 5.7.30 DKIM, 4.7.32 alignment, 5.7.25 rDNS, 5.7.29 TLS, 5.7.26; Outlook 5.7.515, 5.7.509 | Fix DNS, keep domain |
| Reputation | 5.7.1 "unsolicited", "spam", "policy" | Check auth, placement, control test |
| Blocklist | Names a list; Outlook 5.7.511, 5.7.606 | DNS won't help; delist or retire |
| Throttle | Any 4.x.x; Gmail 4.7.28 | Cut volume; never cancel |
| Noise | 5.2.2, 5.3.4, Outlook 5.7.133/5.7.124 | Exclude |

Per domain, shares excluding noise: over 5% bounces = stop now; blocklist over 20% = burned, swap reserve; otherwise the largest group decides (list = fix list; auth = fix DNS, resume reduced; reputation with clean auth = suspect burned; throttle = lower volume 1-2 weeks; none = read by hand).

## 8. Diagnosis
**Floors:** replies 200 sends/domain (at a true 1%, 200 sends show zero replies ~13% of the time); bounce rate 50 sends; composition 30 classified bounces; retiring ~30 days old; a fix 7 days and 200 sends. Count per domain, by sent date, follow-ups included, out-of-office excluded.

**Control test:** same copy and list type from known-good older inboxes, same days and volume, plus seeds. Both poor: rewrite copy. Yours poor only: retire, promote reserve. Both fine, low replies: not deliverability.

**"Nobody replies" triage** (stop at first failure): under 200 sends → bounces over 3% → auth → placement → complaints or blocklist → healthy but no replies = targeting/offer (`offer-and-icp`) → no interested replies = offer → no meetings = the ask (`reply-handling`) → only then copy.

**Verdicts** (one per domain, applies to all its inboxes): warming, too young, insufficient data, list problem or auth problem (keep the domain), throttled (never cancel), needs placement test (never judge by opens), copy problem (buy nothing), not deliverability, burned (stop every inbox on it), keep below threshold (burned, no reserve: lower volume, buy now, swap next week).

**Incidents:** reply drop under half the 4-week average: one campaign, check its list and copy; all, placement, auth, warm-up, bounces; halve volume 1-2 weeks. Blocklisted young domain: replace; established: pause, fix, delist, resume slowly. Nothing works: pause all, audit auth, restart at a quarter volume with known-good copy to a fresh list.

**Test sizing** (95% two-sided, 80% power): sends per variant n = (1.96·√(2p̄(1-p̄)) + 0.84·√(p1(1-p1)+p2(1-p2)))² / (p1-p2)², p̄ = mean rate. 1%→2% ≈ 2,320; 1%→3% ≈ 770; 2%→4% ≈ 1,140. Small senders test bold changes (list, offer), not words.

## Output
Verdict line ("Not ready: no DMARC on 2 of 4 domains"); numbers with working, sourced or `[ASSUMED]`; ordered actions with owner and exact record or setting; stop lines; compliance flags with "not legal advice".

## Related playbooks
`cold-email` · `reply-handling` · `offer-and-icp` · `prospect-research` · `pipeline-and-metrics`.

## Learned from
Margaret (Woodpecker) on Sell Better (Daily Sales Show): mailboxes per domain, sends per mailbox, bounce and reply benchmarks. Sell Better guests: warm-up, backups, data decay. General practice otherwise; provider and legal facts from official sources in `references/compliance.md`.
