# Diagnosis: from symptoms to a verdict per domain

Read this for any deliverability problem: bounces rising, mail in spam, replies gone,
"is this domain burned?". The method: enough data first, then sort the evidence, then
one test that separates the possible causes, then one verdict per sending domain with
its next action. Everything here is general industry practice unless a source is named.

## 1. Floors: minimum data before judging

Below a floor, the correct answer is "not enough data yet" and the domain stays as it is.

| To judge | Minimum | Why |
|---|---|---|
| Reply rate of a domain | 200 sends in the window | At a true 1% reply rate, 150 sends show zero replies about 22% of the time and 200 sends about 13% of the time (0.99^150, 0.99^200). Zero replies on a small sample proves little |
| Bounce rate of a domain | 50 sends | One or two bounces swing a smaller sample by several points |
| Why it bounces (composition) | 30 classified bounces for that domain | Fewer than 30 cannot split list causes from sender causes reliably |
| Retiring a domain | About 30 days of age | Young domains read badly while they warm; unknown age counts as young |
| Whether a fix worked | 7 days and 200 sends after the fix | Reputation recovers slowly; earlier readings mislead |

Exceptions that do not wait for a floor: a bounce rate over 5% on any sample of 50 or
more stops the campaign at once; any authentication refusal is checked and fixed at
once (checking DNS is safe at any sample size); any blocklist mention is looked up.

**Data hygiene before counting.**
- Attribute every bounce and reply to its sending domain. Totals for the whole
  programme hide which domain is the problem.
- Filter by sent date: many tools return a campaign's whole history.
- Count follow-ups as sends.
- Leave out out-of-office replies and bounces from reply counts.
- If an export comes back empty, retry before concluding "no data".

## 2. Bounces sorted by SMTP code

Hard versus soft is too coarse. Sort each bounce by the enhanced status code
(`x.y.z`) in the message, and by its text when the code is generic. `5` = permanent,
`4` = temporary. `scripts/classify_bounces.py` does this for a CSV.

| Group | Typical codes and text | What it means | Domain action |
|---|---|---|---|
| **List** | 5.1.1, 5.1.10 (recipient not found), 5.2.1 (disabled), 5.1.2 / 5.4.4 (no such domain); "user unknown", "does not exist" | The address is bad | Keep the domain. Remove the address, re-verify the list, flag the data source |
| **Auth** | Gmail 4.7.27 / 5.7.27 (SPF), 4.7.30 / 5.7.30 (DKIM), 4.7.32 (From alignment), 4.7.23 / 5.7.25 (reverse DNS), 4.7.29 / 5.7.29 (TLS), 5.7.26 (unauthenticated); Outlook 5.7.515 (authentication level), 5.7.509 (DMARC) | Refused because authentication or policy failed | Fixable. Run `check_auth.py`, fix DNS, do not replace the domain |
| **Reputation** | 5.7.1 with "likely unsolicited", "spam", "reputation", "policy reasons" and no auth problem named | Refused as spam | Suspect. Check auth, then placement and control tests (section 3) |
| **Blocklist** | Text naming Spamhaus, Barracuda, SpamCop or another list; Outlook 5.7.511 (banned sender), 5.7.606 (banned IP) | Listed on a blocklist | DNS fixes will not help. See the blocklist playbook |
| **Throttle** | Any 4.x.x deferral: "try again later", rate limits, Gmail 4.7.28 (over quota) | Temporarily slowed | Cut volume, spread sends, retry. Never cancel a domain for this |
| **Noise** | 5.2.2 (mailbox full), 5.3.4 (too large), Outlook 5.7.133 / 5.7.124 (restricted distribution group), auto-replies | Not about you | Exclude from shares. Restricted-group codes are often the most common code and are not a reputation signal |

Google's codes above are from its sender-guidelines FAQ; Outlook's 5.7.515 is from
Microsoft's high-volume sender announcement (both in `compliance.md` Sources). Other
codes are common provider usage; providers reuse 5.7.1 for many reasons, so read the text.

**Per-domain decision rules** (shares exclude noise and unclassified):

| Situation | Verdict | Next action |
|---|---|---|
| Bounce rate over 5% (50+ sends) | Stop | Pause the domain's campaigns now; classify second |
| Blocklist share over 20% | Blocklisted (burned) | Stop the domain, find the list, swap in a warmed reserve |
| Bounce rate over 3%, mostly list | List problem | Fix the list, keep the domain |
| Mostly auth | Auth problem (fixable) | Fix DNS, re-test, resume at reduced volume |
| Mostly reputation, auth clean | Suspect burned | Placement test, then the control test |
| Mostly throttle | Throttled | Lower volume for 1-2 weeks |
| No dominant group | Mixed | Read unclassified bounces by hand; placement test |

## 3. The control test: burned domain or bad copy?

When placement is poor or replies have collapsed with clean bounces, send the **same
copy** to the same kind of list from a **known-good control set** of inboxes (older
domains with a healthy record), on the same days, at the same volume per inbox.

| Your inboxes | Control inboxes | Conclusion | Action |
|---|---|---|---|
| Poor | Poor | The copy or offer is being filtered or ignored | Rewrite (fewer links, plain text, new angle) before replacing anything |
| Poor | Fine | Your domains are the problem | Retire them; promote reserve; check why they burned (volume, list, warm-up) |
| Fine | Fine, but replies low on both | Not deliverability | Targeting or offer: hand off to `offer-and-icp` or `cold-email` |

Run a seed placement test (seed inboxes at Gmail, Outlook and others) alongside, so
"poor" means measured inbox placement, not a guess from opens.

## 4. "Nobody replies": triage order

Work down the list and stop at the first failure. Most "copy problems" are found
earlier in this list.

1. **Data floor.** Under 200 sends per domain: not enough data. Keep sending to the floor.
2. **Bounces.** Over 3%: list problem. Re-verify before anything else.
3. **Authentication.** Any failure in `check_auth.py`: fix it.
4. **Placement.** Unknown: run a seed test. Mostly spam: section 3 control test.
5. **Complaints and blocklists.** Spam rate at or near 0.3% in Postmaster Tools, or a domain
   blocklist listing: stop that domain.
6. **Targeting and offer.** Healthy delivery and zero or near-zero replies on 200+ sends:
   wrong people or a weak offer (`offer-and-icp`).
7. **Positives versus replies.** Replies but no interested ones: the offer or persona.
8. **Meetings.** Interested replies but no meetings: the ask and reply handling
   (`reply-handling`).
9. **Only then the copy** (`cold-email` review mode).

## 5. Verdict vocabulary

One verdict per domain, each with its next action and what not to do.

| Verdict | Next action | Do not |
|---|---|---|
| Warming | Keep warming; no cold sends | Judge its numbers |
| Too young | Wait until about 30 days | Retire it |
| Insufficient data | Keep sending to the floor | Act on a hunch |
| List problem | Clean the list | Replace the domain |
| Auth problem | Fix DNS | Replace the domain |
| Throttled | Lower volume | Cancel |
| Needs placement test | Run it this week | Guess from opens |
| Copy problem | Rewrite; retest | Buy new domains |
| Not deliverability | Fix targeting or offer | Touch the infrastructure |
| Burned | Stop all its inboxes; promote reserve | Leave half the domain sending |
| Keep below threshold | Burned but no reserve yet: lower volume, buy now, swap next week | Cut capacity to zero without a plan |

Reputation is judged per domain, so a status change applies to every inbox on it.

## 6. Incident playbooks

**Reply rate dropped.** Is today's rate less than half the 4-week average? If not, it is
probably noise. One campaign or all? One: look at that campaign's list and copy. All:
placement test, auth check, warm-up status, bounce sort, in that order. Recovery: pause
the biggest campaign, fix the top cause, halve volume for 1-2 weeks, re-test, resume
when seeds land in the inbox again.

**Bounces spiked.** Stop if over 5%. Sort by code (section 2). List-side: find which list
or source, re-verify, suppress. Sender-side: auth first, then reputation steps.

**Blocklisted.** Find which list. A domain blocklist such as Spamhaus DBL is serious. An IP
listing on a shared provider pool is often the provider's problem; tell them. Minor
lists have delisting forms. Young domain: replace it. Established domain: pause, fix the
cause, request delisting, resume slowly.

**Landing in Promotions or spam.** Strip links, images, HTML and marketing phrasing; test the
stripped version against the original with a placement test.

**Inbox blocked during warm-up.** Young inbox: retire it. Established inbox: lower warm-up
volume and retry.

**Nothing works (72-hour reset).** Pause everything. Full auth audit on every domain. Fix.
Restart at about a quarter of normal volume with known-good copy to a freshly verified
list; watch daily for a week before ramping.

## 7. Reading a test result honestly

A copy or list test needs far more sends than most teams expect. Two-sided 95%
confidence, 80% power, sends **per variant** (from `scripts/sample_size.py`, checked
against the standard two-proportion formula and by simulation):

| Baseline | Variant | Sends per variant |
|---|---|---|
| 1% | 1.5% | about 7,750 |
| 1% | 2% | about 2,320 |
| 1% | 3% | about 770 |
| 2% | 3% | about 3,830 |
| 2% | 4% | about 1,140 |
| 3% | 4.5% | about 2,520 |

With 500 sends per variant and a 1% baseline, only a jump to about 3.7% is reliably
visible. Small senders should test bold changes (a different list or offer), not word
swaps, and read the content of replies alongside the rates. Run both variants on the
same days from comparable inboxes, and read the result only after the full sequence
plus a reply grace period.
