"""Cat's Out-of-Office: write one funny auto-reply line to /output/entry.txt.

Candidates drafted and compared for cat voice, punch, and freshness:
1. "Out of office: my human is on vacation, so all meetings are cancelled,
   all laps are vacant, and I will be screaming at 3 a.m. to maintain morale."
2. "Thank you for your email. My human is on vacation and left me in charge,
   which was brave. Urgent matters will be knocked off the counter in order."
3. "Auto-reply: Human on vacation. I'm in charge, the houseplants are
   hostages, and your email has been marked read by sitting on it."
4. "My human is away. I have seized the warm laptop, cancelled all meetings,
   and scheduled mandatory screaming for 3 a.m. daily."
Winner below merges the acting-manager promotion with two signature cat
behaviours (sitting on things, knocking things off counters) and the
"business naps" deadline twist, which lands the office parody cleanly.
"""
import os

LINE = (
    "Out of office: my human's on vacation, so I'm management now. "
    "Urgent emails get sat on today; everything else gets knocked off "
    "the counter within 3\u20135 business naps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
