
import random
import json
from pathlib import Path
from datetime import datetime, timedelta

CITIES = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta"]

SKILLS = [
    "Python", "python ", "Java", "JavaScript", "React",
    "Node.js", "NodeJS", "SQL", "HTML", "CSS",
    "Machine Learning", "AWS", "Docker", "Git",
    "FastAPI", "Django", "Flutter"
]

JOB_TITLES = [
    "Python Developer", "Software Engineer",
    "Frontend Developer", "Backend Developer",
    "Data Scientist", "ML Engineer",
    "Cloud Engineer", "Full Stack Developer"
]

START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 6, 30)


def random_date(rng, start, end):
    seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=rng.randint(0, seconds))


def generate_data(seed=42):
    rng = random.Random(seed)

    candidates = []

    for i in range(300):
        skills = rng.sample(SKILLS, rng.randint(3, 7))

        candidates.append({
            "candidate_id": f"CAND-{i + 1:04d}",
            "city": rng.choice(CITIES),
            "years_exp": rng.randint(0, 12),
            "raw_skills": skills,
            "resume_text": (
                f"Experienced professional with skills in "
                f"{', '.join(skills)}."
            )
        })

    jobs = []

    for i in range(60):
        required = rng.sample(SKILLS, rng.randint(2, 4))
        remaining = [s for s in SKILLS if s not in required]
        preferred = rng.sample(remaining, 2)

        jobs.append({
            "job_id": f"JOB-{i + 1:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": random_date(
                rng, START_DATE, END_DATE
            ).isoformat()
        })

    outcomes = []

    for i in range(1200):
        job = rng.choice(jobs)
        candidate = rng.choice(candidates)

        job_date = datetime.fromisoformat(job["created_at"])
        applied_date = random_date(rng, job_date, END_DATE)

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied_date.isoformat(),
            "shortlisted": rng.choice([0, 1])
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def save_data(output_dir="data/synthetic", seed=42):
    data = generate_data(seed)

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for name, records in data.items():
        file_path = output_path / f"{name}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

    print("Synthetic data generated successfully!")
    print(f"Candidates: {len(data['candidates'])}")
    print(f"Jobs: {len(data['jobs'])}")
    print(f"Outcomes: {len(data['outcomes'])}")


if __name__ == "__main__":
    save_data()
