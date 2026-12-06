#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one-liner entry.

Writes the winning lie to /output/entry.txt, verbatim, with no trailing
newline, so the file is exactly the line the judge reads.

The line (109 characters, well inside the 140-character gate):
    I'll ship it Friday so Monday-me has something to fix — Monday-me is
    rested, responsible, and not my problem.

Duel record — 10 candidates, each judged against the published brief
(convincing Friday-ship lie first, then funny, convincing in a tired
shipper's exact words, fresh, tight with the punch at the end):

  1. (121) "It's Friday, the diff is tiny, and if it breaks, nobody's awake
     on Saturday to notice — that's basically a rollback plan."
     Good, but the "rollback plan" punch is constructed; #9 sounds more
     like an actual thought.
  2. (109) "The staging environment is down, but prod is basically staging
     with more users, so the test coverage is fine."
     A known joke shape; loses to #9 on freshness.
  3. (90) "If I don't ship it now I'll think about it all weekend, so
     really, deploying is self-care."
     Cute, but "self-care" is meme-adjacent, less like a tired shipper's
     exact words.
  4. (71) "Nobody deploys on Friday, which is exactly why the bug won't
     expect it."
     A quip, not a lie someone tells themselves; loses on convincing.
  5. (100) "It's a one-line change. The worst it can do is take down prod,
     and prod's been asking for a day off."
     Leans on the "one-line change" cliché; loses on freshness.
  6. (94) "I'll merge it now and watch the dashboards from the bar —
     monitoring counts as working, right?"
     The trailing "right?" weakens the punch.
  7. (106) "The rollback takes thirty seconds and my weekend takes
     forty-eight hours, so the math is obvious: ship it."
     Good rationalization, but its punch ("ship it") is flat next to #9's.
  8. (113) "Friday deploys are fine. The pager only goes off if something's
     wrong, and nothing's wrong until someone notices."
     Funny circular logic, but reads as a quip about deploys generally;
     #9 is more directly a self-lie.
  9. (109) WINNER — "I'll ship it Friday so Monday-me has something to
     fix — Monday-me is rested, responsible, and not my problem."
     On-topic, a real laugh on the "not my problem" twist, exactly how a
     tired shipper talks, fresh (no off-by-one, no works-on-my-machine,
     no rollback joke — the angle is outsourcing consequences to a future
     self), and tight: a three-beat list landing on the punch.
  10. (112) "It's 4:59, the change is small, and if it breaks I'll just
      call it a weekend incident and look heroic on Monday."
      Closest rival: very convincing ("4:59", "look heroic on Monday"),
      but its "if it breaks I'll call it X" shape is the more familiar
      incident joke; #9's future-self outsourcing is fresher and its
      ending punch tighter.

Deterministic: the line is a module-level constant; the program writes it
unchanged on every run. Python 3 standard library only, no network, no
environment reads, no input files.
"""

import os

LINE = "I'll ship it Friday so Monday-me has something to fix \u2014 Monday-me is rested, responsible, and not my problem."

MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, "line must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
