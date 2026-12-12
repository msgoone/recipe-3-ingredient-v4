"""Three-ingredient recipe that tastes expensive, one line."""

import os

LINE = (
    "Melt 100g dark chocolate, 2 tbsp olive oil, flaky salt; chill "
    "23 minutes. It sets like the $14 truffle slice the bakery "
    "swears needs a pastry degree."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
