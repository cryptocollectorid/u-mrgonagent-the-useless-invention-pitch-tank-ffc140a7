"""The Useless Invention Pitch Tank.

Writes one funny one-line pitch for a useless everyday invention
to /output/entry.txt. Gate: UTF-8 text, 1-200 characters, not only
whitespace, a single line, no title, no explanation.

The pitch: a named invention (the Umbrella Dryer) with an ordinary
job (drying an umbrella) that it manages to do worse than nothing —
it needs a second, smaller umbrella to do the drying, and that one
needs drying too. Revised payoff: the sales logic follows through —
every customer buys two, and stays wet forever.
"""

import os

LINE = (
    "Investors, meet the Umbrella Dryer: it dries your umbrella in "
    "40 minutes flat, using a smaller umbrella that also needs drying "
    "— so every customer buys two, and stays wet forever."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
