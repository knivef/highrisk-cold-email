# Sequences

The team's standard is 4 emails over about 2 weeks. Most replies come from the first email, but a real share arrive on follow-ups, so a sequence that stops at one send gives those up. More than 4 raises spam complaints faster than replies.

## The 4-step shape

| Step | Day | Job | Shape | Max words |
| --- | --- | --- | --- | --- |
| 1 | 0 | Trigger and relevance | First line from a real signal, one sentence on what the brand does for that category, one interest question | 90 (aim for 50 to 90) |
| 2 | 3 | The mechanism | How it works for a business like theirs, or the specific problem it solves. Reply in the same thread | 100 |
| 3 | 7 | New angle or offer | A different problem, or a useful offer from [plays.md](plays.md) | 100 |
| 4 | 12 | Close the loop | Short. Ask whether to close this, or whether someone else handles payments | 60 |

Send Tuesday to Thursday where the schedule allows, in the prospect's working hours.

## Rules for every sequence

- **Each step stands alone.** Assume they did not read the earlier ones. Never write "as I said" or "following up on my last email".
- **One new idea per step.** If step 2 repeats step 1 in other words, it is a bump with extra text.
- **Rotate the angle, keep the brand facts.** Suggested rotation per brand is below.
- **No link in step 1.** At most one link in later steps, never shortened. The booking link goes out only after a positive reply.
- **Step 2 is usually "proof" in ordinary B2B.** We have no approved customer names or results, so step 2 explains the mechanism precisely. Never invent a customer story to fill the slot. If the rep supplies a real, approved example, use it here.
- **Step 4 is the last email.** After it, no more cold email to that person from any sequence. Honour it.
- **A reply on any channel stops everything** for that person and company. If the rep says the prospect answered on LinkedIn or Telegram, do not write the next step.
- **At most 2 contacts per company** in a sequence.
- **Variants test angles, not words.** If the rep asks for an A/B pair, give two different angles (for example lost card buyers against backup processor), not two phrasings of one.

## Angle rotation by brand

| Brand | Step 1 | Step 2 | Step 3 |
| --- | --- | --- | --- |
| Pure Labs Pay | Their checkout or the segment's processor closures | How pricing is built from their statements, one named contact | Offer: a read on a recent statement. Or the backup processor angle |
| Fiat Pay | Card buyers lost at a crypto-only checkout | Cards and crypto in, fiat out, for small sellers | Offer: a 2-minute fit check |
| Swipe Wire Pay | Card deposits or a new market or licence | Cards and crypto conversion from one provider | Offer: launch payments checklist |
| Card Payz | Card acceptance that mainstream processors won't keep running | Cards only, terms in writing | Offer: a read on a recent statement |
| AltPay | The first-deposit leak | Rails and stablecoin settlement, deposit range | Offer: deposit funnel review |
| Sepa Mint | Stablecoin revenue, euro costs | SEPA to their account or straight to a supplier, records | Third-party payouts, or the two-way angle |
| Offrampr | Recipients who want bank money in their currency | One balance, SWIFT and SEPA, records per payout | Offer: payout cost comparison |
| Onrampr | Suppliers asking for stablecoins, or float | Bank transfer in, stablecoins out | Who it is for: treasury and trading float |
| NexFlow | The bank and auditor question | Registration line and product list | Virtual IBANs and payouts angle |

## Step examples (AltPay to a broker)

**Step 2, day 3**

```
The reason brokers add a second way to collect deposits is usually geography.

Cards approve well in some countries and badly in others, and clients there would rather send a bank transfer.

AltPay gives clients both: Visa and Mastercard, or a transfer over SEPA, ACH, Faster Payments or SWIFT. You're settled in USDT or USDC.

Is deposit approval something you track by country?

{{rep_first_name}}
Not for you? Reply "no" and I'll stop here.
```

**Step 3, day 7**

```
One more idea, then I'll leave you alone.

If it's useful, I can go through {{company_name}}'s deposit flow the way a new client would and send you where I'd expect people to drop off. No call needed.

Want me to do that?

{{rep_first_name}}
Reply "stop" and you won't hear from me again.
```

**Step 4, day 12**

```
I'll close this out on my side.

If deposits are someone else's area at {{company_name}}, point me to them and I'll ask there. Otherwise, good luck with the quarter.

{{rep_first_name}}
Reply "no" and I won't write again.
```

Note what step 4 does not do: it does not say "I never heard back", does not guilt, and does not pitch again.

## Merge tags

Smartlead fills `{{first_name}}`, `{{company_name}}` and any custom column from the lead sheet. Common custom fields in this team's sheets: `{{first_line}}` (a line already written from a verified signal) and `{{category}}`.

- Use only tags the rep's sheet has. If you are unsure, list the tags you used under the sequence so the rep can check the column names.
- Every sentence with a tag must still read naturally when the field is filled with a plain value.
- Never put `{{first_name}}` in a subject line.
- A greeting is optional. "Hi {{first_name}}," is fine; skipping it is also fine. Do not count it as the first line.

## When to stop or rewrite

These are the team's thresholds. Mention them when a rep asks whether a sequence is working.

- A variant with under 0.5% positive replies after 500 sends is killed or rewritten.
- A campaign pauses when bounces pass 3% over the last 100 sends.
- Low replies with healthy delivery is a targeting or offer problem. More volume makes it worse. See [deliverability.md](deliverability.md).
