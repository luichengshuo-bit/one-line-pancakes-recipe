"""Write the one-line pancake recipe to /output/entry.txt, with a local fallback."""

from pathlib import Path

ENTRY_TEXT = "Whisk 1 cup flour, 1 cup buttermilk (1:1), 1 tsp baking powder, 1/2 tsp soda and 1 egg yolk; rest 5 min, fold in 1 egg white whipped to soft peaks, cook at 375°F, flip when bubbles pop and edges dry."


def main() -> None:
    data = ENTRY_TEXT.encode("utf-8")
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_bytes(data)
    except OSError:
        fallback = Path(__file__).resolve().with_name("entry.txt")
        fallback.write_bytes(data)


if __name__ == "__main__":
    main()
