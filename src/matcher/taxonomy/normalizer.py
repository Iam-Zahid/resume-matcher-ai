
import json
import re
from pathlib import Path


TAXONOMY_PATH = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "taxonomy.json"
)


def load_taxonomy() -> dict:
    with open(TAXONOMY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_skills(text: str) -> dict:
    taxonomy = load_taxonomy()

    canonical_skills = set()
    matched_aliases = set()

    for canonical, aliases in taxonomy.items():
        for alias in aliases:

            pattern = (
                r"(?<![A-Za-z0-9_+#.])"
                + re.escape(alias)
                + r"(?![A-Za-z0-9_+#])"
            )

            matches = re.finditer(
                pattern,
                text,
                re.IGNORECASE
            )

            for match in matches:
                canonical_skills.add(canonical)
                matched_aliases.add(match.group(0))

    return {
        "canonical_skills": sorted(canonical_skills),
        "matched_aliases": sorted(matched_aliases)
    }
