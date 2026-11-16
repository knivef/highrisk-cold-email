# Deliverability and diagnosing a quiet campaign

Reps do not set up sending infrastructure, but they ask why emails are not landing and why nobody replies. This page gives the team's standards and a diagnosis order. Infrastructure changes go to whoever runs the sending setup.

## The team's sending standards

| Area | Standard |
| --- | --- |
| Domains | Separate secondary sending domains for each brand. Never the brand's main domain. One brand's problem must not spread to another |
| Mailboxes | 2 to 3 per domain, each a real person with a name and signature |
| Authentication | SPF, DKIM and DMARC on every domain |
| Warm-up | At least 2 to 3 weeks before cold sends, kept running at a low level after |
| Volume | 25 new contacts per mailbox per day to start. Follow-ups count toward the daily load |
| Content | Plain text, no images, no attachments, no link in step 1, no link shorteners |
| Tracking | Open tracking off. Opens are unreliable and the tracking pixel hurts placement. Measure replies |
| Lists | Verify every address before upload. Skip unverifiable catch-all addresses on new domains. Drop role addresses (info@, support@) on new domains. Never use bought "high-risk merchant" lists of unknown origin |
| Per company | At most 2 contacts per sequence |
| Suppression | One global list across all brands: customers, partners, unsubscribes, competitors, do-not-contact. Permanent |

## Thresholds

| Signal | Action |
| --- | --- |
| Bounces above 3% over the last 100 sends | The campaign pauses. Re-verify the list |
| Bounce rate target | Under 2% |
| Spam complaints | Keep under 0.1%. Never near 0.3% |
| A variant under 0.5% positive replies after 500 sends | Kill or rewrite it |
| A mailbox on a blocklist or landing in spam | Pull it from rotation and tell the person who runs sending |

## "Nobody is replying": diagnose in this order

Ask the rep for the numbers first: sends, bounces, replies of any kind, positive replies, and how long the campaign has run. Then work down the list. The cause is usually higher up than people expect.

1. **Is it reaching the inbox?** High bounces, zero replies of any kind (not even "no thanks" or out-of-office), or a new domain sending at full volume all point to placement. Ask whether a seed test or Google Postmaster Tools shows a problem. Copy cannot fix this.
2. **Is it the right list?** Wrong role (support inboxes, junior staff), wrong vertical for the brand, companies with no visible payment problem, or stale data. A reply pattern of "not my area" or "we don't do that" means targeting.
3. **Is there a reason to write now?** A list with no trigger gets a fraction of the replies a signal-based list gets. Ask what the trigger was. If there is none, suggest a play from [plays.md](plays.md).
4. **Is the offer worth answering?** If the ask is a call and the email offers nothing before it, try a lower step: a fit check, a statement read, a question about their setup.
5. **Is it the copy?** Only now. Check length, whether the first line is about them, whether the subject looks like a pitch, whether it reads as mass mail. Offer to review the draft.

Tell the rep which level you think it is and why. Do not start by rewriting the email when the numbers point to delivery or targeting, and do not suggest sending more. More volume on a campaign that gets under 1% replies burns domains faster.

## Things reps ask

- **"Can I add a link to the site in the first email?"** No. Links in a first cold email hurt placement and the prospect can find the site from the domain. Put the link in a reply once they are interested.
- **"Can I attach the one-pager?"** Not in a cold email. Send it when they ask for information.
- **"Can I turn open tracking on to see who is interested?"** No. It makes placement worse and the numbers are not real.
- **"Can I send from my main brand address to look more legitimate?"** No. If that domain gets flagged, the brand's real correspondence suffers.
- **"Can I email the same company from another brand?"** No. One company, one brand, with a 90-day lock.
- **"Can I buy a list?"** No. Unknown-origin lists bring bounces, spam traps and legal exposure.
