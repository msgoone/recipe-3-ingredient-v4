"""Truffle-slice impostor: three pantry items, one cold set."""

from pathlib import Path

RECIPE = (
    "Melt 100g dark chocolate, 2 tbsp olive oil, flaky salt; chill 23 minutes. "
    "It sets like the $14 truffle slice the bakery swears needs a pastry degree."
)


def serve() -> str:  # chill, slice, act innocent
    assert 1 <= len(RECIPE) <= 160, len(RECIPE)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")
    return RECIPE


if __name__ == "__main__":
    print(serve())
