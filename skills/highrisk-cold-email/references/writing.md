# Writing the email

## Contents

1. The voice
2. Structures that work
3. First lines
4. The one sentence about the brand
5. The ask
6. Subject lines
7. Sign-off and opt-out
8. Worked examples
9. A typical bad draft, fixed
10. Phrases to avoid

## The voice

A payments person who noticed something about their business and is saying it plainly. A peer, not a vendor. Use contractions. Short sentences. If it sounds like a brochure, rewrite it.

Adjust to the reader:

- **Owner of a small store:** direct and practical. They do everything themselves and read on a phone.
- **Head of payments or operations:** precise. Name rails, methods and currencies correctly. They will notice a vague claim.
- **CFO or founder at a larger company:** very short, understated, one idea.

"You" and "your" should outnumber "I" and "we".

## Structures that work

Pick the one that fits the facts you have. Do not force a framework onto an email that reads well without one.

| Shape | Use when | Skeleton |
| --- | --- | --- |
| Observation, problem, brand, ask | You have a real signal from their site or a post | You show X. That usually means Y. The brand does Z. Worth a look? |
| Segment reality, brand, ask | No specific signal | Most [category] hit Y. The brand does Z for [category]. Is that true for you? |
| Trigger, implication, ask | New licence, new market, event, launch | You just did X. The piece that usually lags is Y. Question about Y? |
| Situation, complication, question | Senior reader, consultative | You do X. That gets harder when Y. How are you handling Y today? |
| Observation and one question | Maximum brevity, founder or C-level | You show X. Would Z be useful? |

Two or three short paragraphs. One line each for the ask and the sign-off.

## First lines

The first line is what shows in the inbox preview next to the subject. It must be about them and it must be true.

**The test:** remove the first line. If the rest of the email still makes sense without it, the line was decoration. A good first line leads into the problem.

Good first lines come from things you can point to:

- What their checkout or deposit page shows. "Your checkout takes Zelle and crypto only right now."
- What their terms say. "Your affiliate terms list wire and USDT as the payout options."
- A dated public change. "You added the Anjouan licence to the footer last month."
- An event listing. "Saw you're exhibiting at iFX EXPO Dubai in March."
- Their own public words. Quote or paraphrase closely and say where.

Bad first lines:

- Praise you cannot back up. "Love what you're building."
- A fact with no link to payments. "Saw you went to the University of Leeds."
- A pain you guessed. "I know your processor shut you down."
- Anything about yourself. "My name is Alex and I work at..."
- "I saw your website and wanted to reach out."

Keep it under 25 words. If the lead row includes a first line that was already written and approved (often a `{{first_line}}` field), use it as given.

## The one sentence about the brand

State the mechanism in plain words, for their category, using only facts from the brand's "May say" list.

- Weak: "We are a leading high-risk payment solutions provider."
- Strong: "Offrampr lets you fund one balance in USDT and pay each affiliate to their bank account, in their currency."

One sentence, two at most. Features beyond the one that matches their problem belong in later steps.

## The ask

One question that can be answered in a few words.

- Interest: "Worth a look?" "Is that worth 2 minutes?"
- About their setup: "How are you handling bank transfer deposits today?"
- Routing: "Are you the right person for payments, or should I ask someone else?"
- Offer: "Want me to take a look at a recent statement?"

Never in a first email: a calendar link, "do you have 30 minutes", two questions, or "let me know your thoughts".

## Subject lines

The subject's only job is to look like something worth opening. Short, plain and a little boring works best because it reads like a note from a colleague.

- 2 to 4 words, all lowercase.
- A topic, not a pitch. Their topic, in their words.
- No first name, no company name merge tag, no numbers or percent signs, no question marks unless the question is specific, no emojis.
- Never fake "re:" or "fwd:".
- Avoid words that read as spam: free, guarantee, approval, urgent, offer, risk.

| Vertical | Options |
| --- | --- |
| Nutra, peptides, kratom | card checkout · checkout payments · backup processor · processing terms · card payments |
| iGaming | card deposits · deposit methods · usdt to eur · new market payments · affiliate payouts |
| Forex, CFD, prop | deposit funnel · trader deposits · bank transfer deposits · trader payouts · funding methods |
| Affiliates, payouts | affiliate payouts · payout runs · usdt payouts · commission payments |
| EU crypto to EUR | usdt to eur · euro settlement · sepa payouts |
| Onramp | supplier payments · stablecoin float |
| Events | ifx dubai · meeting at ice · london summit |
| Partners | referral question · your broker clients · merchants you turn away |

Follow-ups in the same thread keep the subject. Sent as a reply, the tool adds "Re:" by itself, which is honest because it is a real thread.

## Sign-off and opt-out

```
{{rep_first_name}}
If this isn't relevant, reply "no" and I won't write again.
```

Variations of the opt-out line, to avoid sending identical text thousands of times:

- Not for you? Reply "no" and I'll stop here.
- If payments aren't your area, tell me and I won't follow up.
- Reply "stop" and you won't hear from me again.

No "Best regards", no title block, no logo, no legal footer written into the body. The brand's postal address lives in the mailbox signature set in the sending tool (required for recipients in the United States). If the rep does not know whether it is set, tell them to check.

## Worked examples

These show the shape. Do not reuse them word for word; identical copy across many sends looks like bulk mail and gets filtered.

**Pure Labs Pay, supplement store, checkout signal**

```
Subject: card checkout

Saw that {{company_name}}'s checkout takes Zelle and crypto only right now.

Supplement brands in that spot usually lose the buyers who only pay by card, and most got there after a processor closed the account.

Pure Labs Pay does card processing built for supplement brands, with underwriting that knows the category and every term shown before you sign.

Worth a 2-minute fit check?

{{rep_first_name}}
If this isn't relevant, reply "no" and I won't write again.
```

**AltPay, prop firm, funding page signal**

```
Subject: trader deposits

{{company_name}}'s funding page lists card and crypto for challenge fees, with no bank transfer option.

For prop firms that's usually where traders in card-unfriendly countries drop off.

AltPay collects trader payments by Visa, Mastercard and bank transfer (SEPA, ACH, Faster Payments and more) and settles to you in USDT or USDC.

How are you handling traders who can't pay by card today?

{{rep_first_name}}
Not for you? Reply "no" and I'll stop here.
```

**Offrampr, affiliate network, terms page signal**

```
Subject: affiliate payouts

Your affiliate terms list wire and USDT as the payout options.

Networks holding USDT usually hit the same snag: some affiliates want money in their bank account, in their own currency, and wires to a long list of countries get slow and costly.

Offrampr lets you fund one balance in USDT and pay each affiliate to their bank account by SWIFT or SEPA. They never touch crypto.

Already solved on your side?

{{rep_first_name}}
If payments aren't your area, tell me and I won't follow up.
```

**Sepa Mint, EU operator, no specific signal, segment opener**

```
Subject: usdt to eur

Most EU operators taking player deposits in USDT still pay salaries, suppliers and licence fees in euros, and that last step is rarely smooth.

Sepa Mint converts stablecoins to EUR and pays by SEPA to your business account, or straight to a supplier, with records your accountant and bank can use.

Is that a live problem at {{company_name}}?

{{rep_first_name}}
Reply "stop" and you won't hear from me again.
```

**NexFlow, crypto-earning business outside Canada**

```
Subject: regulated settlement

Businesses that earn in crypto usually hear the same thing from their bank and their auditor. They want to know who converted it and whether that company is registered.

NexFlow is a Canadian-registered payments company (FINTRAC MSB, Bank of Canada PSP). You accept crypto and settle in fiat, with virtual IBANs and global payouts.

Is that question coming up for {{company_name}}?

{{rep_first_name}}
If this isn't relevant, reply "no" and I won't write again.
```

## A typical bad draft, fixed

**Before:**

```
Subject: Guaranteed High-Risk Merchant Account Approval in 24 Hours!!

Hi John, I hope this email finds you well! My name is Sam and I'm with Card Payz, a leading provider of high-risk payment solutions. We also work with our sister brand Swipe Wire Pay. We offer guaranteed approval, rates from 3.5%, no reserve and next-day settlement, with no KYC for most merchants. Do you have 30 minutes this week for a quick call? Book here: https://cal.com/...
```

**What is wrong, in order of seriousness:**

1. Guaranteed approval, twice. Breaks the first rule and reads as a scam.
2. A rate, a reserve claim, a settlement time and "no KYC". None is an approved line.
3. Names a second brand and calls it a sister brand.
4. A link and a meeting request in a first email.
5. Subject is a pitch with numbers, capitals and exclamation marks.
6. Opens with a greeting cliche and an introduction. Nothing about the prospect.
7. Calls the merchant "high-risk". No opt-out line.

**After (needs the rep to supply the vertical and one fact about the prospect):**

```
Subject: card payments

{{first_line}}

Businesses in {{category}} usually find card acceptance is the piece mainstream processors won't keep running.

Card Payz does card processing only, for merchants in that position.

Are you the right person to ask about payments at {{company_name}}?

{{rep_first_name}}
If this isn't relevant, reply "no" and I won't write again.
```

## Phrases to avoid

**Dead openers:** I hope this email finds you well · hope you're doing well · my name is · I came across your profile · I wanted to reach out · quick question (as the opener) · I know you're busy.

**Vendor words:** leading provider · solutions · best-in-class · cutting-edge · seamless · leverage · synergy · game-changer · revolutionize · unlock · take it to the next level · one-stop shop · tailored.

**Follow-up killers:** just checking in · bumping this · following up on my previous email · did you see my last email · I never heard back · touching base · circling back.

**Machine-written tells:** "It's not X, it's Y" contrasts · a question the next sentence answers ("The result? ...") · lists of three with "no X, no Y, no Z" · a colon before a reveal · "Here's the thing" · "I'll be honest".

**House style:** no em dashes, no double hyphens, no exclamation marks, numbers written in full.
