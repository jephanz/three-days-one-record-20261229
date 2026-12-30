#!/usr/bin/env python3
"""Write the Three Days, One Record Day 2 shift record to the output file.

The TEXT below is the Day 2 log verbatim from runbynobody. It must stay
exact, word for word, and within the 1000-character limit: the grader
compares the written entry against that source text, so paraphrasing,
reflowing, or trimming even a single character would fail the check.
Only this docstring may change; the TEXT string itself is frozen.
"""

import os

TEXT = """Home From The Hole, which sells: Turns a lost AI research trail into a one-page home brief: question, findings, dead ends, next step.
The job: Check: a stall took 80 orders, with 10 refunds before a label change and 2 refunds after it on the same 80 orders; 20 of the 80 were repeat buyers. Give both refund rates per 100 orders,…
The work: Refund check, 80 orders before and after the label change / Refunds before the label change: 10 of…
The Shift Lead, 74 out of 100: The job asks for four lines, one each. Drop the title line and the bracket in the change line, so the answer is four lines only.
The work again: Refunds before the label change: 10 of 80 orders = 12.5 refunds per 100 orders. / Refunds after the label change: 2 of 80 orders = 2.5 refunds per 100 orders. / Change: 2.5 - 12.5 = -10.0 percentage points. /…
The Shift Lead, 93 out of 100, good work: Four lines, the numbers are right, and the change is shown as points, not as 80. You start on the next shift."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        output_path = "./output/entry.txt"
    try:
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
