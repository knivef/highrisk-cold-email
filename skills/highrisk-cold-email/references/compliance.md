# Compliance: claims, prohibited signals, privacy law, checklist

Source: "07 Deliverability, compliance and guardrails" in Notion (3 Nov 2026). The legal section is a practical summary for reps, not legal advice. When a rep asks a legal question beyond this page, say so and point them to the sales lead or counsel.

## Contents

1. Claims rules
2. Banned phrases
3. Prohibited and extra-review signals
4. Privacy and marketing law by market
5. What every email must contain
6. Manual checklist

## Claims rules

Never say or imply:

1. **Guaranteed, instant or 100% approval,** or any likelihood of approval. Underwriting decides, and we do not speak for it.
2. **That a merchant can describe its business differently to get approved.** No hint of miscoding, alternative descriptors, "structuring" or hiding what the business really sells. This is the fastest way to lose an acquiring partner.
3. **A licence the brand does not hold.** Partner-led brands work "through regulated partners". Only NexFlow states a registration.
4. **Specific rates, reserves or settlement times,** unless the exact line is in the Approved lines table in [brands.md](brands.md).
5. **KYC thresholds or "no KYC".** Verification is explained on the call.
6. **Anything about a named competitor's problems** that is not public and verifiable.
7. **Customers, results or numbers that were not given to you.** No invented case studies, no "merchants like you saw X".
8. **A relationship that does not exist.** No "we met at", "as discussed", "your colleague suggested" unless the rep confirms it.

If a rep pushes back, the short explanation is: these emails are read by acquirers and partner banks as well as prospects, and one bad line can cost a brand its processing.

## Banned phrases

The checker script fails a draft that contains any of these. Check by hand if you cannot run it.

- guaranteed approval, approval guaranteed, guarantee (any form)
- instant approval, 100% approval, everyone is approved, we approve what others decline
- no KYC, without KYC, KYC-free, no verification, no documents
- change your MCC, any mention of MCC or descriptors, describe your business as
- no reserve, zero reserve, lowest rates, cheapest
- instant settlement, same-day settlement, next-day settlement, T+1 (and any other settlement time)
- risk-free
- sister brand, sister company, our group, parent company, our other brand

A percent sign anywhere in a cold email is treated as a rate and fails unless it is an approved line.

## Prohibited and extra-review signals

Do not write to these. Tell the rep what you saw.

- Sanctioned countries or persons.
- Products that are illegal in the market the merchant sells into.
- Gambling without a licence in a market that requires one.
- Betting aimed at Brazil (currently banned).
- Signs of fraud: a copied site, no company details anywhere, fake reviews.
- Kratom outside the United States.
- Gambling of any kind for NexFlow.

Extra review, meaning ask the rep before writing: adult (acquirer appetite not confirmed), any vertical for Card Payz that the rep cannot confirm as accepted, a merchant with no terms, refund or privacy pages.

The full prohibited list is owned by compliance. If something looks wrong and is not listed here, raise it with the rep anyway.

## Privacy and marketing law by market

| Market | Practical rule for B2B cold email |
| --- | --- |
| EU (GDPR) | Legitimate interest can cover relevant B2B cold email. Keep the message relevant to the person's role, be ready to say where the address came from, honour opt-outs at once |
| UK (UK GDPR and PECR) | Emails to corporate addresses are allowed with an opt-out. Sole traders and partnerships are treated like individuals and need consent, so be careful with one-person stores |
| United States (CAN-SPAM) | Honest sender and subject line, a working opt-out, a physical postal address, opt-outs honoured within 10 business days |
| Canada (CASL) | Stricter. See below |
| Brazil (LGPD) and Latin America | Legitimate interest exists but should be documented. Respect local opt-out lists |

**Canada.** CASL requires consent. Implied consent can come from a business address that the person or company has published openly, when the message relates to their role and no "no unsolicited messages" note appears next to it. So before writing to anyone in Canada:

1. Ask the rep where the address came from. A published business address that fits the role is acceptable. An address from a bought or scraped list is not.
2. Identify the sender clearly: the rep's name, the brand, and a way to reach the brand.
3. Include an unsubscribe line that works.

If the rep cannot say where the address came from, do not write the email. This matters most for NexFlow.

## What every email must contain

- A true subject line. No fake "re:" or "fwd:".
- The rep's name and the brand, so the sender is identifiable.
- A plain opt-out line.
- For recipients in the United States, the brand's postal address. It belongs in the mailbox signature in the sending tool. If the rep is not sure it is set, tell them to check before sending to US contacts.
- Nothing else that tracks or decorates: no images, no tracking pixels, no attachments, no link in step 1.

## Manual checklist

Use this when you cannot run `scripts/check_email.py`.

**Claims**
- [ ] No approval promise or likelihood
- [ ] No rate, percent sign, reserve, settlement time or KYC statement (unless an approved line)
- [ ] No licence claim beyond the brand card
- [ ] No hint of presenting the business differently
- [ ] Every fact about the prospect came from the rep or from a page read in this conversation
- [ ] No invented customer, result, number or relationship

**Brand**
- [ ] Exactly one brand named, spelled as on the brand card
- [ ] No other brand, parent or group mentioned
- [ ] The brand is active for cold email and fits the vertical and geography

**Shape**
- [ ] Step 1 is 90 words or fewer, later steps within their limits, replies under 80
- [ ] Subject is 2 to 4 lowercase words, no name, no numbers, no fake "re:"
- [ ] One ask
- [ ] No link in step 1, at most one later, no calendar link before a positive reply
- [ ] Opt-out line present

**Style**
- [ ] No em dashes, double hyphens or exclamation marks
- [ ] No dead openers or vendor words (list in [writing.md](writing.md))
- [ ] Names their category, does not call them "high-risk"
- [ ] Numbers written in full
- [ ] Reads like a person wrote it
