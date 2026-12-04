# Compliance for cold outreach

**Not legal advice; check your own counsel.** Plain-language summary of rules common to
B2B cold email and calls, checked against official sources on 3 December 2026 (list at
the end). Laws differ and change: ask a lawyer before a new country, volume or a
regulated industry.

## 1. Every cold email, everywhere
- True From name, own sending domain, no misleading headers; honest subject, no fake "Re:"/"Fwd:"; clearly a business message.
- Sender's postal address in every email (US law requires it).
- Free working opt-out needing no more than a reply or one web page: "If this isn't relevant, reply 'no thanks' and I won't email you again."
- Honour opt-outs the same day across every campaign, inbox and teammate via one suppression list; never sell or share the address.
- Record each contact's source, date and why they fit (role). Write only about what their role covers; no consumer addresses or personal social accounts.
- **Honest opt-out:** never "if I don't hear back I'll assume you're not interested" in a sequence that keeps sending. Promise to stop only on an explicit action that really stops every touch.

## 2. US: CAN-SPAM (FTC guide)
No B2B exception ("The law makes no exception for business-to-business email"); no prior consent needed. No misleading headers; subject reflects content; disclose it is an ad; valid postal address (street, registered PO box or private mailbox); clear opt-out, honoured within **10 business days**, working for **30 days** after sending, no fee or data beyond the email address; opted-out addresses never sold or transferred. Penalty up to $53,088 per email (2025 level; no 2026 adjustment). A company that hires a sender stays liable.

## 3. EU: GDPR plus national e-privacy law
- A work email like `first.last@company` is personal data. Basis for cold B2B is usually **legitimate interests**, Art. 6(1)(f); Recital 47 says direct marketing "may be regarded as" one. Write a balancing test once per campaign type (role-relevant, expected, low intrusion, easy opt-out).
- **Art. 21(2)-(3):** anyone may object to direct marketing at any time, no balancing; suppress permanently.
- **Art. 14:** when data came from elsewhere, say who you are, the purpose and **the source** by the first communication: a short line or privacy-notice link in email 1, plus the source record.
- **Germany:** UWG §7(2) no. 2 bans advertising email without the addressee's prior express consent; "addressee" covers businesses; the §7(3) customer exception needs all its conditions. **Treat cold email to Germany as not allowed without consent.**
- **Austria:** TKG 2021 §174 requires prior consent (narrow customer exception); WKO reads it as a general consent rule; respect the RTR "ECG-Liste". **Not allowed without consent.**
- Other EU countries differ and no official EU-wide table exists: check each; treat strict ones as opt-in.

## 4. UK: UK GDPR plus PECR (ICO B2B guidance)
- PECR's email consent rule does not cover **corporate subscribers** (companies, LLPs, Scottish partnerships, government bodies): email without prior consent.
- **Sole traders and some partnerships** are individuals: consent or soft opt-in only.
- Always identify yourself and give an opt-out address. UK GDPR still applies to named work addresses (legitimate interests, right to object, tell them the source). Keep a corporate "do not email" list.
- PECR was amended by the Data (Use and Access) Act 2025: check current ICO pages.

## 5. Canada: CASL (CRTC)
Consent first, express or implied. **Conspicuous publication** counts only if the person (or someone for them) published the address, it does not refuse unsolicited messages, and the message fits their business role; third-party or scraped addresses do not qualify; the sender proves all three (CompuFinder, Federal Court of Appeal). Identify the sender with contact details; unsubscribe honoured within **10 business days**. Penalties up to $1M (individuals) and $10M (businesses) per violation. **Default:** email only addresses they published on their company site, role-relevant; else get consent or use another channel.

## 6. Calls and texts
- **US TCPA:** autodialed, artificial or prerecorded calls or texts to mobiles need prior express consent (written for telemarketing); since FCC's February 2024 ruling **AI voices count as artificial**. Solicitation to residential subscribers only 8 a.m.-9 p.m. local. Most B2B calls are exempt from the Do Not Call Registry (except retail nondurable office or cleaning supplies), but many "direct dials" are personal mobiles: keep an internal do-not-call list and honour every stop request. States add rules.
- **UK:** screen live B2B calls against both TPS and CTPS plus your own list; call a registered number only with that person's specific agreement; unregistered business numbers OK if they have not objected. Identify yourself, show your number; recorded calls need consent.
- **EU:** many countries require consent for calls; Germany needs at least presumed consent even for businesses.

## 7. One-click unsubscribe (RFC 8058)
Headers `List-Unsubscribe: <https://...>` (one HTTPS URI; `mailto:` optional) and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`; the URL identifies recipient and list so the POST completes with no redirect, cookies or login; a valid DKIM signature covers both headers. Gmail: honour in 48 hours; Yahoo: 2 days. Most tools add them; check raw headers. Keep the plain body opt-out too.

## 8. Before-sending check
- [ ] Countries listed; Germany, Austria and strict countries excluded without consent; Canadian addresses pass conspicuous publication.
- [ ] UK split: corporate yes, sole traders and partnerships only with consent.
- [ ] Source, date and role-fit per contact; legitimate-interest note for EU/UK.
- [ ] Opt-out, real identity, postal address in every email; privacy notice for EU/UK.
- [ ] Suppression applied, opt-outs flow back same day; no "stop on silence" promise.
- [ ] Calls: TPS/CTPS screened; no autodialed, prerecorded or AI-voice calls to US mobiles without consent; hours respected.

## Sources (checked 3 December 2026)
- Google sender guidelines: https://support.google.com/a/answer/81126 and FAQ (bulk, spam rate, 48 h, codes, Nov 2025): https://support.google.com/a/answer/14229414; Postmaster Tools change: https://support.google.com/mail/answer/16594218
- Yahoo sender requirements: https://senders.yahooinc.com/best-practices/
- Microsoft, Outlook high-volume sender requirements (2 Apr 2025, updated 30 Apr): https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730; SNDS: https://sendersupport.olc.protection.outlook.com/snds/
- RFC 8058: https://www.rfc-editor.org/rfc/rfc8058
- FTC CAN-SPAM guide: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business; penalty adjustment: https://www.federalregister.gov/documents/2025/01/17/2025-01361/adjustments-to-civil-penalty-amounts; no 2026 adjustment: https://public-inspection.federalregister.gov/2026-18853.pdf
- FTC Telemarketing Sales Rule: https://www.ftc.gov/business-guidance/resources/complying-telemarketing-sales-rule; DNC Q&A: https://www.ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0
- 47 CFR 64.1200: https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200; FCC 24-17 (AI voices): https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf
- GDPR: https://eur-lex.europa.eu/eli/reg/2016/679/oj (articles via https://gdpr-info.eu)
- Germany UWG §7: https://www.gesetze-im-internet.de/uwg_2004/__7.html; Austria TKG §174: https://www.ris.bka.gv.at/eli/bgbl/i/2021/190/P174/NOR40238632; WKO: https://www.wko.at/internetrecht/e-mail-fax-telefonwerbung-telekommunikationsgesetz-detail
- ICO B2B marketing: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/; email: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/electronic-mail-marketing/; telephone: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/telephone-marketing/
- CRTC CASL FAQ: https://crtc.gc.ca/eng/com500/faq500.htm; implied consent: https://crtc.gc.ca/eng/com500/guide.htm

ICO, CRTC, FCC, eCFR and RIS pages blocked automated reading on the check date; their points came from official search listings and WKO. Re-read them directly before relying on them.
