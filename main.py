import os
import sys
from pathlib import Path

RECIPE_TEXT = (
    "Grandma's recipe: steep a pinch of saffron in jasmine tea, stir with an "
    "amberwood spoon, simmer over cedar logs, then walk away. It's best when "
    "you can barely smell it."
)
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")


def validate_recipe(text: str) -> str:
    if not text.strip():
        raise ValueError("Recipe text must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Recipe text must be a single line.")
    if not (1 <= len(text) <= 199):
        raise ValueError(f"Recipe length {len(text)} must be between 1 and 199 characters.")
    return text


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    validated = validate_recipe(RECIPE_TEXT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(output_path.parent, 0o755)
    except OSError:
        pass
    output_path.write_text(validated, encoding="utf-8", newline="")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return output_path


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT_PATH
    write_entry(target)

