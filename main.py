"""Hot Honey Butter Toast — entry for the Midnight Toast Recipe Contest.

Writes one toast recipe to /output/entry.txt.
"""

from pathlib import Path

RECIPE = """Hot Honey Butter Toast

Toast 1 thick slice of white bread until golden at the edges, crisp outside, soft inside. While it is hot, spread 1 tbsp salted butter on top so it melts into the crumb. Drizzle 1 tbsp runny honey in ribbons, then scatter a pinch of chilli flakes and a pinch of flaky sea salt. Sweet heat, salty crunch — the honey turns sticky and golden, the chilli hums, and the salt makes every bite pop. Ready in 3 minutes. Eat it warm."""

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = RECIPE.strip() + "\n"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
