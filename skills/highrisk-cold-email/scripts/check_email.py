#!/usr/bin/env python3
"""Check a cold email draft against the mechanical rules of the highrisk-cold-email skill.

Usage:
    python3 scripts/check_email.py <file> "<Brand>" <step>

    <file>   text file holding one draft, or - to read from standard input.
             An optional first line "Subject: ..." is checked as the subject.
    <Brand>  the brand the email is sent from, for example "Pure Labs Pay".
    <step>   1, 2, 3, 4 or reply.

Exit code 0 when there is no FAIL, 1 when there is at least one, 2 on bad usage.

The script catches mechanical problems only. It cannot tell whether a fact about
the prospect is true, or whether the email reads like a person wrote it.

When a brand is added, renamed or put on hold, update BRANDS and ACTIVE below
and references/brands.md together.
"""

import re
import sys

# ---------------------------------------------------------------- levers

WORD_LIMITS = {"1": 90, "2": 100, "3": 100, "4": 60, "reply": 80}
SUBJECT_MAX_WORDS = 4

BRANDS = {
    "Pure Labs Pay": [r"pure labs pay", r"pure labs", r"purelabs"],
    "Fiat Pay": [r"fiat pay", r"fiatpay"],
    "Swipe Wire Pay": [r"swipe wire pay", r"swipe wire", r"swipewire"],
    "Card Payz": [r"card payz", r"cardpayz"],
    "AltPay": [r"altpay", r"alt pay"],
    "Sepa Mint": [r"sepa mint", r"sepamint"],
    "Offrampr": [r"offrampr"],
    "Onrampr": [r"onrampr"],
    "NexFlow": [r"nexflow", r"nex flow"],
    "Zepapay": [r"zepapay", r"zepa pay"],
    "SPS": [r"sps"],
    "Offramper": [r"offramper"],
    "Ape Card": [r"ape card", r"apecard"],
    "BlipFire": [r"blipfire", r"blip fire"],
}
ACTIVE = [
    "Pure Labs Pay", "Fiat Pay", "Swipe Wire Pay", "Card Payz", "AltPay",
    "Sepa Mint", "Offrampr", "Onrampr", "NexFlow",
]
MAY_STATE_LICENCE = ["NexFlow"]

# (pattern, message). Matched case-insensitively against subject and body.
BANNED = [
    (r"guarant", "approval or outcome guarantee ('guarantee' in any form)"),
    (r"\b(instant|100 ?%|everyone is|always) approv", "approval promise"),
    (r"approve what others", "approval promise"),
    (r"\b(no|without|zero|skip)\s+(kyc|kyb|verification|documents)\b", "'no KYC' style claim"),
    (r"\bkyc[- ]free\b", "'no KYC' style claim"),
    (r"\bmcc\b", "mentions MCC (reads as a miscoding hint)"),
    (r"\bdescriptors?\b", "mentions descriptors (reads as a miscoding hint)"),
    (r"describe your business as", "suggests presenting the business differently"),
    (r"\b(no|zero|without)\s+(rolling\s+)?reserves?\b", "reserve claim"),
    (r"\b(lowest|cheapest)\b", "price claim"),
    (r"\brates?\s+(from|of|as low as|starting)\b", "states a rate"),
    (r"%", "percent sign reads as a rate (allowed only for an approved line in brands.md)"),
    (r"(?<!sepa )\binstant(ly)?\b", "'instant' reads as a settlement or approval time"),
    (r"\b(same|next)[- ]day\b", "settlement or go-live time"),
    (r"\bt\+\d\b", "settlement time"),
    (r"\brisk[- ]free\b", "risk-free claim"),
    (r"\bsister (brand|company)\b", "links the brand to another brand"),
    (r"\bour (group|other brands?)\b", "links the brand to another brand"),
    (r"\bparent company\b", "links the brand to another brand"),
]

DEAD_PHRASES = [
    r"hope this (email|message) finds you", r"hope you('| a)re (doing )?well", r"\bmy name is\b",
    r"came across your (profile|website|company)", r"wanted to reach out", r"i know you('| a)re busy",
    r"just checking in", r"\bbump(ing)?\b", r"following up on my (previous|last)",
    r"did you (see|get) my (last|previous)", r"never heard back", r"touching base", r"circl(e|ing) back",
]

VENDOR_WORDS = [
    r"leading provider", r"\bsolutions?\b", r"best[- ]in[- ]class", r"cutting[- ]edge", r"\bseamless(ly)?\b",
    r"\bleverag(e|ing)\b", r"\bsynerg", r"game[- ]chang", r"\brevolutioni[sz]e", r"\bunlock\b",
    r"next level", r"one[- ]stop", r"\btailored\b", r"here'?s the thing", r"i'?ll be honest",
]

SUBJECT_SPAM = [r"\bfree\b", r"\bapprov", r"\burgent\b", r"\boffer\b", r"\brisk\b", r"\basap\b"]

OPT_OUT = re.compile(
    r"reply\s+[\"'“”‘’]?(no|stop)\b|unsubscribe|opt[- ]?out|"
    r"won'?t\s+(write|follow up|hear|email)|i'?ll\s+(stop|leave it)|remove you",
    re.I,
)
LINK = re.compile(
    r"https?://|www\.|\{\{[^}]*link[^}]*\}\}|\b[a-z0-9-]+\.(com|io|co|net|org|me|xyz|app|ai)\b",
    re.I,
)
BOOKING = re.compile(r"cal\.com|calendly|savvycal|booking_link|book a (call|time|meeting|demo)", re.I)
MEETING_ASK = re.compile(
    r"\b(15|20|30|45|60)[- ]?(min|mins|minutes)\b|\bquick call\b|\bhop on\b|\bjump on\b", re.I
)


def usage():
    print(__doc__.strip())
    sys.exit(2)


def words(text):
    return re.findall(r"\{\{[^}]+\}\}|[A-Za-z0-9$€£][A-Za-z0-9'’.,/$€£+-]*", text)


def main():
    if len(sys.argv) != 4 or sys.argv[1] in ("-h", "help"):
        usage()
    path, brand, step = sys.argv[1], sys.argv[2].strip(), sys.argv[3].strip().lower()
    if step not in WORD_LIMITS:
        print("Step must be 1, 2, 3, 4 or reply.")
        sys.exit(2)
    canonical = {b.lower(): b for b in BRANDS}
    if brand.lower() not in canonical:
        print('Unknown brand "%s". Known brands: %s' % (brand, ", ".join(BRANDS)))
        sys.exit(2)
    brand = canonical[brand.lower()]

    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [ln.rstrip() for ln in raw.strip().splitlines()]

    fails, warns, infos = [], [], []

    # ------------------------------------------------------------ split
    subject = None
    if lines and re.match(r"\s*subject\s*:", lines[0], re.I):
        subject = lines[0].split(":", 1)[1].strip()
        lines = lines[1:]
    body_lines = [ln for ln in lines]
    while body_lines and not body_lines[0].strip():
        body_lines.pop(0)

    opt_idx = None
    for i in range(len(body_lines) - 1, -1, -1):
        if OPT_OUT.search(body_lines[i]):
            opt_idx = i
            break
    # Only treat it as the opt-out line when it sits in the last three non-empty lines.
    non_empty = [i for i, ln in enumerate(body_lines) if ln.strip()]
    if opt_idx is not None and opt_idx not in non_empty[-3:]:
        opt_idx = None
    if step == "reply":
        opt_idx = None  # a reply needs no opt-out line, and "you won't hear from us" is its content

    counted = list(body_lines)
    if opt_idx is not None:
        counted = counted[:opt_idx]
    while counted and not counted[-1].strip():
        counted.pop()
    if counted and len(words(counted[-1])) <= 3 and not re.search(r"[.?]$", counted[-1].strip()):
        counted.pop()  # sign-off line
    body = "\n".join(counted).strip()
    full = "\n".join(body_lines)
    everything = ((subject or "") + "\n" + full)
    low = everything.lower()

    # ------------------------------------------------------------ brand
    if brand not in ACTIVE:
        fails.append("%s is not sold by cold email (on hold or another channel). See references/brands.md." % brand)
    named = []
    for b, pats in BRANDS.items():
        for p in pats:
            if re.search(r"\b" + p + r"\b", low):
                named.append(b)
                break
    others = [b for b in named if b != brand]
    for b in others:
        fails.append('names another brand: "%s". One brand per email.' % b)
    if step == "1" and brand not in named:
        warns.append("the brand is not named. The sender should be identifiable.")

    # ------------------------------------------------------------ claims
    for pat, msg in BANNED:
        m = re.search(pat, low)
        if m:
            fails.append('%s: "%s"' % (msg, everything[m.start():m.end()].strip() or m.group(0)))
    if brand not in MAY_STATE_LICENCE:
        if re.search(r"\bfintrac\b|\bmsb\b|\b(fully |is |are )?licen[cs]ed\b", low):
            fails.append("licence claim. Partner-led brands work 'through regulated partners'.")
        elif re.search(r"\bregulated\b(?!\s+partners?)", low):
            warns.append("'regulated' without 'partners'. Partner-led brands work 'through regulated partners'.")
    if re.search(r"\bkyc\b|\bkyb\b", low) and not any("KYC" in f for f in fails):
        warns.append("mentions KYC or KYB. Verification is explained on the call.")
    if re.search(r"\b(within|in)\s+\d+\s+(hours?|days?|business days?)\b|\b24[- ]hours?\b", low):
        warns.append("states a turnaround time. Keep it only if the rep confirmed the team can meet it.")
    if re.search(r"[$€£]\s?\d", everything):
        warns.append("money amount. Check it is on the brand's 'May say' list in references/brands.md.")
    if re.search(r"\b\d+(\.\d+)?\s?[km]\b", low):
        warns.append("abbreviated number (K or M). Write numbers in full.")
    if re.search(r"case study|\b\d+x\b|(increased|reduced|cut|grew|boosted) by \d", low):
        warns.append("result or case study claim. Use only if the rep supplied it.")
    if re.search(r"\bhigh[- ]risk\b", low):
        warns.append("calls them 'high-risk'. Name their category.")

    # ------------------------------------------------------------ style
    if "—" in everything:
        fails.append("em dash")
    if "–" in everything:
        fails.append("en dash. Write ranges with 'to'.")
    if re.search(r"(?<!-)--(?!-)", everything):
        fails.append("double hyphen")
    if "!" in everything:
        fails.append("exclamation mark")
    for p in DEAD_PHRASES:
        m = re.search(p, low)
        if m:
            fails.append('dead phrase: "%s"' % m.group(0))
    for p in VENDOR_WORDS:
        m = re.search(p, low)
        if m:
            warns.append('vendor wording: "%s"' % m.group(0))

    # ------------------------------------------------------------ shape
    n = len(words(body))
    limit = WORD_LIMITS[step]
    if n > limit:
        fails.append("%d words, limit for this step is %d" % (n, limit))
    elif step == "1" and n < 40:
        warns.append("%d words. Step 1 usually needs 50 to 90 to carry a signal, the brand and an ask." % n)

    link_count = len(list(LINK.finditer(full)))
    if step == "1" and link_count:
        fails.append("link in step 1")
    elif step in ("2", "3", "4") and link_count > 1:
        fails.append("%d links. At most one after step 1." % link_count)
    if step != "reply" and BOOKING.search(full):
        warns.append("booking link or 'book a call' before a positive reply")
    if step == "1" and MEETING_ASK.search(body):
        warns.append("asks for a meeting in a first email. Fine only for event meetings.")

    q = body.count("?")
    if step == "1" and q == 0:
        warns.append("no question. Step 1 should end on one easy ask.")
    if step in ("1", "2", "3") and q > 1:
        warns.append("%d questions. One ask per email." % q)

    we = len(re.findall(r"\b(i|we|our|us|my|i'm|i'll|i'd|we're|we've)\b", body.lower()))
    you = len(re.findall(r"\b(you|your|yours|you're|you've|you'd)\b", body.lower()))
    if step in ("1", "2") and we > you:
        warns.append("more 'I/we' (%d) than 'you' (%d). Lead with their situation." % (we, you))

    if step != "reply" and opt_idx is None:
        fails.append("no opt-out line")

    if re.search(r"\[[^\]\n]{2,40}\]|\bTBD\b|\bXXX\b|<[a-z _]{3,30}>", full):
        warns.append("unfilled placeholder")

    # ------------------------------------------------------------ subject
    if subject is None:
        if step == "1":
            warns.append("no 'Subject:' line to check")
    else:
        sw = words(subject)
        if len(sw) > SUBJECT_MAX_WORDS:
            fails.append("subject is %d words, limit %d" % (len(sw), SUBJECT_MAX_WORDS))
        if re.sub(r"\{\{[^}]+\}\}", "", subject) != re.sub(r"\{\{[^}]+\}\}", "", subject).lower():
            fails.append("subject has capitals. Use lowercase.")
        if re.search(r"\d", subject):
            fails.append("subject has a number")
        if re.match(r"\s*(re|fwd?)\s*:", subject, re.I):
            fails.append("fake 're:' or 'fwd:' in subject")
        if re.search(r"\{\{\s*first_?name\s*\}\}", subject, re.I):
            fails.append("first name in subject")
        if "?" in subject:
            warns.append("question mark in subject. Statements usually do better.")
        for p in SUBJECT_SPAM:
            m = re.search(p, subject.lower())
            if m:
                warns.append('subject word that reads as spam: "%s"' % m.group(0))
        if re.search(r"[^\x00-\x7F]", subject):
            warns.append("non-ASCII character or emoji in subject")

    # ------------------------------------------------------------ info
    tags = sorted(set(re.findall(r"\{\{[^}]+\}\}", everything)))
    if tags:
        infos.append("merge tags: " + " ".join(tags))
    nums = sorted(set(re.findall(r"[$€£]?\d[\d,.]*", body)))
    if nums:
        infos.append("numbers to verify against the brand card: " + " ".join(nums))

    # ------------------------------------------------------------ report
    print("check_email: %s, step %s" % (brand, step))
    print("Words: %d (limit %d)" % (n, limit))
    for f in fails:
        print("FAIL  " + f)
    for w in warns:
        print("WARN  " + w)
    for i in infos:
        print("INFO  " + i)
    verdict = "FAIL" if fails else "PASS"
    print("Result: %s (%d fail, %d warn)" % (verdict, len(fails), len(warns)))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
