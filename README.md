# highrisk-cold-email

A Claude skill for the sales team: writes, reviews and fixes B2B cold emails for the group's high-risk payment brands, inside the claims rules.

## What reps can ask it

- "Cold email for AltPay to this prop firm: <site>"
- "4-step Smartlead sequence for the crypto-only checkout play"
- "Which brand should email this lead?"
- "Fix my draft" (paste it)
- "They replied with this, what do I send?" (paste the reply)
- "Subject lines for affiliate networks"
- "Event email for iFX Dubai", "partner email to a broker CRM vendor"
- "Why is nobody replying to this campaign?"

## Install

In Claude Code (the repo is private, so each rep's GitHub account needs access):

```
/plugin marketplace add knivef/highrisk-cold-email
/plugin install highrisk-cold-email@highrisk-cold-email
```

In the Claude apps, upload `dist/highrisk-cold-email.skill` as a skill instead.

## Layout

```
highrisk-cold-email/                 this repo
├── README.md
├── CHANGELOG.md
├── .claude-plugin/                  plugin.json and marketplace.json
├── skills/highrisk-cold-email/      the skill
│   ├── SKILL.md                     workflow, hard rules, output format
│   ├── references/
│   │   ├── brands.md                brand cards, router, "may say" and "waits for the call", approved lines
│   │   ├── verticals.md             problems, contacts, signals and openers per vertical
│   │   ├── writing.md               structures, first lines, subjects, worked examples
│   │   ├── sequences.md             the 4-step shape, angle rotation, merge tags
│   │   ├── plays.md                 trigger campaigns, offers, events, partners
│   │   ├── replies.md               reply types and objections
│   │   ├── compliance.md            claims rules, banned phrases, privacy law, checklist
│   │   └── deliverability.md        sending standards, diagnosing a quiet campaign
│   ├── scripts/check_email.py       mechanical check of a draft
│   ├── evals/                       test cases
│   └── LICENSE-NOTICE.md
├── highrisk-cold-email-workspace/   test runs, by iteration
└── dist/                            packaged .skill file
```

## Where the content comes from

| Content | Source | As of |
| --- | --- | --- |
| Brand map, router, scoring | Notion: Qualified Calls Engine, page 02 | 3 Nov 2026 |
| Email sequence shape, caps, thresholds | Notion: Qualified Calls Engine, page 03 | 3 Nov 2026 |
| Claims rules, privacy summary | Notion: Qualified Calls Engine, page 07 | 3 Nov 2026 |
| Plays and event calendar | Notion: Qualified Calls Engine, pages 03 and 08 | 3 Nov 2026 |
| Brand positioning and licence | Notion: Zepapay, Brands table | 3 Nov 2026 |
| Per-brand facts for six brands | `~/Claude/payment-brand-collaterals/content.py` | 26 Oct 2026 |
| General cold email method | coreyhaines31/marketingskills, `cold-email` skill (MIT) | Nov 2026 |

## Keeping it current

Most changes are one file:

| When this changes | Edit |
| --- | --- |
| A brand's facts, status, ICP, or the router | `references/brands.md` |
| The sales lead approves a rate or timing line for cold email | The "Approved lines" table at the end of `references/brands.md` |
| A brand is added, renamed or put on hold | `references/brands.md` and the `BRANDS` and `ACTIVE` lists in `scripts/check_email.py` |
| A new banned phrase | `references/compliance.md` and `BANNED` in `scripts/check_email.py` |
| Word limits or sequence timing | `references/sequences.md` and `WORD_LIMITS` in `scripts/check_email.py` |
| New events | The table in `references/plays.md` |

After a change, bump the version in `SKILL.md` and `.claude-plugin/plugin.json`, add a CHANGELOG entry, repackage `dist/`, and push.

## Check a draft by hand

```bash
python3 skills/highrisk-cold-email/scripts/check_email.py draft.txt "AltPay" 1
```

The last argument is the step: 1, 2, 3, 4 or reply.

## Open items (marked CONFIRM in the skill)

- Volume threshold between Fiat Pay and Pure Labs Pay.
- Whether peptide and kratom card processing is live for Pure Labs Pay and Fiat Pay. The skill currently treats both as priority list only.
- Card Payz accepted verticals.
- Adult appetite at the acquirers for Swipe Wire Pay.
- No facts beyond one positioning line for Fiat Pay, Swipe Wire Pay, Card Payz and Onrampr, so their emails stay general.
- Approved lines table is empty: no rate, reserve, settlement time or KYC line may be used in cold email yet.
- Whether each brand's postal address is set in the Smartlead mailbox signatures (needed for US recipients).
- Partner terms, so partner emails say "a referral arrangement" only.
- Whether the team can keep a 24-hour turnaround on fit checks and statement reads.
