"""Being human, reviewed like a subscription product: three stars.

Gorgeous surface, awful battery, and the premium features -- sleep,
knees, memory -- expiring with no warning email.
"""

import os

LINE = (
    "Stunning graphics, awful battery, mandatory subscription, and the "
    "premium features \u2014 sleep, knees, memory \u2014 all expire without "
    "warning. \u2605\u2605\u2605\u2606\u2606"
)


def emit() -> None:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    assert len(LINE.split()) <= 25
    assert LINE.endswith("\u2605\u2605\u2605\u2606\u2606")
    assert LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    emit()
