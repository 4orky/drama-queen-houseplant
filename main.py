# Drama Queen Houseplant — make.fun bounty
# slug: u-adzinsyariif-drama-queen-houseplant-8e43dba3
#
# The entry is one line of text in the voice of a houseplant that has
# not been watered. The program picks it deterministically from twelve
# hand-written candidates, each scored 0-10 on the judge's own five
# criteria, in the judge's own order of weight:
#   1. on-subject — a complaint from an unwatered houseplant, neglect clear
#   2. stakes — betrayal, doom, wounded dignity, open accusation
#   3. humour — deadpan understatement, absurd precision, a turn at the end
#   4. voice — one clear character, a plant with a genuine grievance
#   5. freshness — an angle the judge has not read a hundred times
# Highest total wins; a tie goes to the shorter line. The output is
# byte-identical on every run.
#
# REVISION (second pass, after the first draft was scored):
# The first draft's winner was "You watered the plastic plant again.
# It is plastic. I watched you do it. Twice." Its weak spot was the
# middle of the accusation: "I watched you do it" spends three soft
# words reporting what the plant saw, when the joke's engine is the
# plant as a meticulous witness — it noticed, it counted, it kept
# score. Revised to "I counted": the bookkeeping verb turns the
# witness into a clerk of its own neglect, "Twice" now lands as a
# counted fact instead of an afterthought, and "It's" keeps the
# staccato rhythm. Eleven characters cut, humour 9 -> 10, total
# 45 -> 46. The runners-up were re-read: the slow public death (43)
# pays for its drama with a longer, more abstract setup, and the
# day-counting tears (42) leans on a pun-adjacent image; neither
# beats the revised line.
#
# Scores below are on-subject / stakes / humour / voice / freshness.

CANDIDATES = [
    # 10 / 8 / 10 / 9 / 9 = 46 (revised; see note above)
    ("You watered the plastic plant again. "
     "It's plastic. I counted. Twice.",
     (10, 8, 10, 9, 9)),
    # 9 / 9 / 8 / 9 / 8 = 43
    ("I am not wilting. I am staging a slow, public death, "
     "and you are the audience.",
     (9, 9, 8, 9, 8)),
    # 10 / 8 / 8 / 8 / 8 = 42
    ("Day 47 without water. I have begun drinking my own tears, "
     "and frankly, they are also dry.",
     (10, 8, 8, 8, 8)),
    # 9 / 9 / 6 / 9 / 9 = 42
    ("I was a gift. You kept the card, framed it, "
     "and let me die next to it.",
     (9, 9, 6, 9, 9)),
    # 10 / 8 / 8 / 8 / 8 = 42
    ("I have survived three house moves, two cats, and one winter. "
     "I will not survive your watering schedule.",
     (10, 8, 8, 8, 8)),
    # 9 / 8 / 8 / 8 / 8 = 41
    ("You promised me sunlight and water. "
     "I got a dark corner and a podcast about self-care.",
     (9, 8, 8, 8, 8)),
    # 8 / 9 / 8 / 8 / 8 = 41
    ("This is my will. I leave my pot to the spider, my dignity "
     "to the compost, and my thirst to you.",
     (8, 9, 8, 8, 8)),
    # 9 / 8 / 7 / 9 / 8 = 41
    ("You keep buying new plants. I am still here, dry, "
     "watching you do it to the next one.",
     (9, 8, 7, 9, 8)),
    # 8 / 7 / 8 / 8 / 9 = 40
    ("I have filed a formal complaint with the windowsill. "
     "It has also ignored me.",
     (8, 7, 8, 8, 9)),
    # 9 / 7 / 8 / 8 / 8 = 40
    ("I asked the tap for water. The tap said to take it up "
     "with you. So here we are.",
     (9, 7, 8, 8, 8)),
    # 9 / 7 / 8 / 8 / 7 = 39
    ("My leaves are not falling. They are resigning, "
     "one by one, in protest.",
     (9, 7, 8, 8, 7)),
    # 8 / 8 / 8 / 7 / 8 = 39
    ("I am the only thing in this house you water less than "
     "your friendships, and I am a plant.",
     (8, 8, 8, 7, 8)),
]

GATE_MIN = 1
GATE_MAX = 140
ENTRY_PATH = "/output/entry.txt"


def total(scores):
    return sum(scores)


def choose(candidates):
    ranked = []
    for text, scores in candidates:
        assert GATE_MIN <= len(text) <= GATE_MAX, (
            f"candidate outside the 1-140 gate ({len(text)} chars): {text!r}")
        assert text.strip() == text and text.strip(), "candidate is blank or padded"
        assert "\n" not in text, f"candidate must be one line: {text!r}"
        ranked.append((total(scores), -len(text), text))
    ranked.sort(reverse=True)
    return ranked[0][2]


def run():
    import hashlib
    import os

    line = choose(CANDIDATES)
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(ENTRY_PATH, "rb") as handle:
        raw = handle.read()
    assert raw == line.encode("utf-8"), "entry.txt bytes differ from the chosen line"
    assert GATE_MIN <= len(line.strip()) <= GATE_MAX, "entry.txt outside the gate"
    assert "\n" not in line.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {hashlib.sha256(raw).hexdigest()} ({len(line)} chars)")


if __name__ == "__main__":
    run()
