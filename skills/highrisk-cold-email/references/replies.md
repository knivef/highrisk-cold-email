# Handling replies

The sequence's job ends when someone answers. What the rep sends in the next few minutes decides whether the reply becomes a call. The team's target is an answer to every positive reply within 15 working minutes, so keep reply drafts short and ready to send.

## What to return

1. **Reply type** (from the table below), in one line.
2. **The draft**, in a code block, under 80 words, in the language the prospect wrote in.
3. **Before you send:** anything the rep must confirm or add (a fact you do not have, a booking link, a source for the email address).

The same hard rules apply to replies as to cold emails. The pressure to break them is higher here because the prospect is asking directly. A direct question about rates, approval or KYC gets an honest "I'll confirm that on a short call", never a guess.

## Reply types

| Type | Looks like | Draft |
| --- | --- | --- |
| Interested | "Tell me more", "Sounds relevant" | Answer anything they asked in one or two sentences, then offer the call with the booking link |
| Meeting request | "Can we talk Thursday?" | Confirm, send the booking link, or accept their time if the rep says it works |
| Question | "What does it cost?", "Do you take X?", "Which countries?" | Answer only what [brands.md](brands.md) lets you answer. For the rest, say the rep will confirm on a short call, and offer the link |
| Objection | "We already have a processor", "Not a priority", "Too expensive" | Answer once, briefly, and make it easy to say no. See the table below |
| Referral | "Talk to Dana, she runs payments" | Thank them. Draft a separate short email to Dana that names who referred us |
| Not now | "Try me in Q2", "After launch" | Thank them, ask when to check back if they gave no date. One or two lines |
| Not interested | A clear no | One polite line. No pitch, no "may I ask why" |
| Wrong person | "Not my area" | Ask once who handles payments. Otherwise stop |
| Out of office | Auto-reply | No draft. Tell the rep the return date and any stand-in named |
| Remove me | "Unsubscribe", "Stop", "Remove me", a threat to report | One line confirming they will not hear from us again. Nothing else. Remind the rep to add them to the global suppression list, which covers every brand |
| Auto-reply | Ticket created, no-reply mailbox | No draft |

**Name the next step.** When an answer waits for the call, say "on a short call" in the draft, so the prospect knows why they are being sent a link and how much time it takes.

**Booking:** use `{{booking_link}}` unless the rep gave the link. Offer specific times only if the rep gave them. Never invent availability.

**Flag for a careful read before sending** when the reply contains a legal threat, a pricing negotiation, a compliance question you cannot answer from the brand card, an angry tone, or anything ambiguous. Say so above the draft.

## Objections and questions common in this market

| They say | Approach | Never |
| --- | --- | --- |
| "What are your rates?" | Pricing depends on what they sell, volume and processing history, so the rep gives a real number on a call, in writing before anything is signed. For Pure Labs Pay: the rate is built from their recent statements | A number, a range, "from X%", "competitive" |
| "Do you guarantee approval?" | No one honest can. Say what review looks at (the business, the site, processing history) and that they will know where they stand quickly | Any likelihood, "almost always", "we approve what others decline" |
| "Are you licensed? Who is the bank?" | Partner-led brands: the brand works through regulated partners, and the rep walks through the setup on a call. NexFlow: state the registration line from the brand card | Naming a licence, bank or acquirer that is not on the brand card |
| "Are you a broker or a reseller?" | Be straight: the brand works through regulated partners, and they deal with one named contact. Terms are shown in writing before signing | "We are the direct acquirer", unless the brand card says so |
| "Do I need to do KYC? What documents?" | Verification is part of onboarding and depends on the business. The rep explains exactly what is needed on the call | "No KYC", a threshold, "light" or "minimal" checks |
| "We've been burned before" | Acknowledge it in one line without drama. Point to what is concrete: terms in writing before signing, one named contact. Offer a low-commitment step (a fit check, a statement read) | Trashing other providers |
| "We already have a processor" | Fine. Name the one situation where businesses like theirs still add a second option (a backup before a peak, a method their clients ask for). Ask if it applies | Claims about their current provider |
| "How fast is settlement?" or "How fast can we go live?" | The rep confirms on the call. It depends on the setup | A time, "instant", "same day", "next day" |
| "Do you take [vertical or country]?" | If the brand card says yes, say yes. If it is not on the card, the rep confirms | Guessing |
| "Send me more info" | One specific thing: the brand's one-pager if the rep has it, plus one easy question. The rate card goes out only after a call or with the sales lead's approval | A deck, several attachments |
| "How did you get my email?" | The true source, which the rep must supply (for example "your address is listed on your site's contact page"). Offer to remove them | Any invented source |
| "Can you help us get around [a rule, a decline reason, a restriction]?" | No. Say plainly that the brand onboards businesses as they are. If the business is legitimate and fits, offer the call | Any suggestion of describing the business differently |

## Examples

**Question about rates (AltPay)**

```
Fair question. Pricing depends on your volume, the mix of card and bank transfer deposits, and where your clients are, so I'd rather give you a real number than a range.

It takes about 15 minutes, and you get it in writing before anything is signed: {{booking_link}}

{{rep_first_name}}
```

**"We already have a PSP" (Offrampr)**

```
Makes sense, most networks do.

The case where teams still add us is when part of the affiliate base wants bank payouts in their own currency and the current setup only does wire or crypto.

If that's not you, no problem at all, and I'll close this out.

{{rep_first_name}}
```

**Remove me**

```
Done. You won't hear from us again.
```

## After the reply

Remind the rep, in one line, of whichever applies:

- Positive: log the stage in Breakcold and make sure the sequence has stopped on every channel.
- Not now: set the reminder for the date given.
- Remove me: global suppression list.
- Referral: the new contact counts toward the limit of 2 contacts per company.
