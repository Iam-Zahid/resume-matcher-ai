
import json
from pathlib import Path


OUTPUT_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "golden_eval.json"
)

ROLE_FAMILIES = {
    "AI/ML": {
        "job": "Junior Machine Learning Engineer",
        "core": ["Python", "PyTorch", "scikit-learn", "Pandas"],
        "strong": ["Python", "TensorFlow", "Pandas", "NumPy"],
        "adjacent": ["Python", "Pandas", "NumPy", "Matplotlib"],
        "wrong": ["Java", "Spring Boot", "Oracle", "Hibernate"]
    },
    "Backend": {
        "job": "Junior Python Backend Developer",
        "core": ["Python", "FastAPI", "SQL", "Pytest"],
        "strong": ["Python", "Django", "SQL", "Git"],
        "adjacent": ["Python", "Pandas", "NumPy", "Jupyter"],
        "wrong": ["Java", "Spring Boot", "Oracle", "Hibernate"]
    },
    "Frontend": {
        "job": "Junior Frontend Developer",
        "core": ["JavaScript", "React", "HTML", "CSS"],
        "strong": ["JavaScript", "Vue.js", "HTML", "CSS"],
        "adjacent": ["HTML", "CSS", "Figma", "UI Design"],
        "wrong": ["Java", "Spring Boot", "Oracle", "Docker"]
    },
    "Data": {
        "job": "Junior Data Analyst",
        "core": ["Python", "SQL", "Pandas", "Power BI"],
        "strong": ["Python", "SQL", "NumPy", "Excel"],
        "adjacent": ["Excel", "PowerPoint", "Statistics", "Reporting"],
        "wrong": ["Java", "Spring Boot", "React", "Hibernate"]
    }
}


def create_resume(skills, experience, length, role, score):
    if experience == "fresh_graduate":
        background = (
            "Recent graduate with academic coursework "
            "and personal projects."
        )
    else:
        background = (
            "Experienced professional with relevant "
            "technical work and practical responsibilities."
        )

    if score == 3:
        project = (
            f"Completed practical {role} projects using "
            "the required technology stack."
        )
    elif score == 2:
        project = (
            f"Completed related projects and practical work "
            f"using technologies relevant to {role}."
        )
    elif score == 1:
        project = (
            "Completed academic projects involving related "
            "technical and analytical skills."
        )
    else:
        project = (
            "Worked on projects using a different technical "
            "stack despite having a similar engineering title."
        )

    text = (
        f"{background} "
        f"Technical skills include {', '.join(skills)}. "
        f"{project}"
    )

    if length == "long":
        text += (
            " Additional experience includes problem solving, "
            "documentation, teamwork, debugging, learning new "
            "technologies, and completing assigned project tasks. "
            "Maintained project documentation and collaborated "
            "with team members to complete technical objectives."
        )

    return text


def generate_dataset():
    records = []

    for family, config in ROLE_FAMILIES.items():
        for index in range(30):

            if index < 8:
                score = 3
                skills = config["core"]
            elif index < 16:
                score = 2
                skills = config["strong"]
            elif index < 23:
                score = 1
                skills = config["adjacent"]
            else:
                score = 0
                skills = config["wrong"]

            experience = (
                "fresh_graduate"
                if index % 2 == 0
                else "experienced"
            )

            length = (
                "short"
                if index % 2 == 0
                else "long"
            )

            candidate_text = create_resume(
                skills,
                experience,
                length,
                family,
                score
            )

            pair_id = f"GE-{len(records) + 1:03d}"

            records.append({
                "pair_id": pair_id,
                "role_family": family,
                "job": {
                    "title": config["job"],
                    "required_skills": config["core"]
                },
                "resume": {
                    "candidate_id": f"{pair_id}-C",
                    "experience_level": experience,
                    "resume_length": length,
                    "skills": skills,
                    "resume_text": candidate_text
                },
                "relevance_score": score,
                "hard_negative": score == 0,
                "label_reason": {
                    3: "All core skills represented with relevant project evidence.",
                    2: "Strong related technical skills with a limited gap.",
                    1: "Adjacent skills but missing the main required combination.",
                    0: "Similar engineering context but incompatible core stack."
                }[score]
            })

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)

    print(f"Generated {len(records)} evaluation pairs.")
    print(f"Saved to: {OUTPUT_PATH}")

    for family in ROLE_FAMILIES:
        count = sum(
            1 for item in records
            if item["role_family"] == family
        )
        print(f"{family}: {count} pairs")

    hard_negatives = sum(
        1 for item in records
        if item["hard_negative"]
    )

    print(f"Hard negatives: {hard_negatives}")
    print(
        f"Hard negative percentage: "
        f"{hard_negatives / len(records) * 100:.1f}%"
    )


if __name__ == "__main__":
    generate_dataset()
