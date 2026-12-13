"""A product review of being human, from a disappointed customer.

The brief asks for one sentence of at most 25 words that closes with a
star rating. The angle is a subscription product: gorgeous surface,
awful battery, and the premium features -- sleep, knees, memory --
quietly expiring without any warning email.
"""

import os

LINE = (
    "Stunning graphics, awful battery, mandatory subscription, and the "
    "premium features \u2014 sleep, knees, memory \u2014 all expire without "
    "warning. \u2605\u2605\u2605\u2606\u2606"
)


def main() -> None:
    # The field wants one sentence, 25 words or fewer, 1..180 characters,
    # closing with a star rating.
    assert 1 <= len(LINE) <= 180, "line length out of range"
    assert "\n" not in LINE, "line must not contain a newline"
    assert len(LINE.split()) <= 25, "over the 25-word cap"
    assert LINE.rstrip()[-1] in "\u2605\u2606", "must close with a star rating"
    assert LINE.endswith("\u2605\u2605\u2605\u2606\u2606"), "rating must be three of five stars"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"

    # MAKEFUN_OUTPUT_DIR lets local runs redirect away from /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
