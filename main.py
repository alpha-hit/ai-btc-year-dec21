#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

Brief: one sharp line, 180 characters or fewer, committing to whether AI
stocks or Bitcoin outperform over the next 12 months, and saying why.
Judged pairwise by a sharp macro investor/editor: conviction first, then
clarity and memorable phrasing.

Three original candidates drafted for this entry:
  1. "Bitcoin wins: AI's $400B-a-year GPU binge depreciates in three
     years, but no earnings miss can print a 21,000,001st coin."
     (depreciation vs fixed supply; memorable, but scarcity-only)
  2. "AI stocks win: hyperscalers turn $400B of capex into rent on every
     token, while Bitcoin's only dividend is a bid from the next
     believer."
     (cash-flow toll; strong, but the toll angle is the crowded one)
  3. "Bitcoin wins by Dec 2027: two rate cuts send ETF money chasing 450
     new coins a day, while AI multiples must survive $400B of annual
     capex."
     (chosen, then tightened below: a falsifiable date, the exact
     post-halving supply of
     450 coins/day, the liquidity channel that favours the scarce
     asset first, and the capex bill AI valuations must keep clearing)

The mechanism in one breath: easier money reaches a fixed-supply asset
through ETF flows immediately, while AI stocks must re-earn priced-for-
perfection multiples against a recurring ~$400B annual capex and
depreciation treadmill. Same liquidity, opposite execution risk.
"""

# Revision pass: "earn back" beats "survive" (capex is a bill that comes
# due, not weather), and "every year" makes the treadmill recurring
# rather than one-off, which is the whole asymmetry against a coin
# whose new supply is capped at 450 a day no matter the price.
LINE = (
    "Bitcoin wins by Dec 2027: two rate cuts send ETF money chasing "
    "450 new coins a day, while AI stocks must earn back $400B of "
    "capex every year."
)


def main() -> None:
    assert len(LINE) <= 180, f"line is {len(LINE)} chars, limit is 180"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.startswith("Bitcoin wins"), "line must commit to a side"
    print(LINE)


if __name__ == "__main__":
    main()
