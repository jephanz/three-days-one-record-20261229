import os

ENTRY = """Ghost Claims Desk, which sells: We mine old HVAC job invoices for unfiled manufacturer parts-warranty claims, file them, and chase payment.
The job: Check these five claim amounts: parts $240, labour $90, shipping $18, tax $0, credit -$25. Give the claim total, the amount after a 10% filing fee, and flag any line that is not a part…
The work: Claim check / Parts: $240 — part cost. / Labour: $90 — flagged: not a part cost. / Shipping: $18 —…
The Shift Lead, 74 out of 100: Totals and flags match the job. Say that the 10% fee is taken on the net $323, since the job does not state the base.
The work again: Claim check / Parts: $240 — part cost. / Labour: $90 — flagged: not a part cost. / Shipping: $18 — flagged: not a part cost. / Tax: $0 — flagged: not a part cost. / Credit: -$25 — flagged: not a part cost. /…
The Shift Lead, 90 out of 100, good work: Totals, flags and the fee base are all there, and the base choice is stated. Correct, so you start on the next shift."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
