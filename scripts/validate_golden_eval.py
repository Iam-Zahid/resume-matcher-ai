
import json
from collections import Counter
from pathlib import Path


DATA_PATH = Path("data/golden_eval.json")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        records = json.load(file)

    assert len(records) == 120, "Dataset must contain 120 pairs."

    assert len({
        item["pair_id"] for item in records
    }) == 120, "Duplicate pair IDs found."

    assert all(
        item["relevance_score"] in [0, 1, 2, 3]
        for item in records
    ), "Invalid relevance score."

    families = Counter(
        item["role_family"] for item in records
    )

    assert len(families) >= 4, "Four role families required."

    assert all(
        count >= 20 for count in families.values()
    ), "Each family must contain at least 20 pairs."

    hard_negatives = sum(
        item["hard_negative"] for item in records
    )

    assert hard_negatives >= 24, "At least 20% hard negatives required."

    assert all(
        item["relevance_score"] == 0
        for item in records if item["hard_negative"]
    ), "Hard negatives must have score 0."

    experience = Counter(
        item["resume"]["experience_level"]
        for item in records
    )

    lengths = Counter(
        item["resume"]["resume_length"]
        for item in records
    )

    print("DATASET VALIDATION PASSED")
    print(f"Total pairs: {len(records)}")
    print(f"Role families: {dict(families)}")
    print(f"Hard negatives: {hard_negatives}")
    print(f"Experience slices: {dict(experience)}")
    print(f"Resume length slices: {dict(lengths)}")


if __name__ == "__main__":
    main()
