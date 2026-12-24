
# Smart Resume-to-Job Matching Assistant

**Engineering RFC – Week 1**

**Objective:** Design a fast, explainable, and fair resume-to-job matching system that supports 50,000 candidates and 5,000 active jobs.

## 1. Two-Stage Architecture Flow

The system uses two stages:

### Stage 1 – Fast Candidate Retrieval
- Extract and normalize candidate and job skills.
- Use a skill inverted index and vector similarity search.
- Retrieve the top 100 relevant jobs in under 25 ms.

### Stage 2 – Explainable Re-ranking
- Compare required and preferred skills.
- Calculate a match score from 0–100.
- Identify matched and missing skills.
- Generate final ranked results in under 125 ms.

**Target:** Total response time under 150 ms at p95.

## 2. Canonical Skill Taxonomy

Different names for the same skill will be converted into one standard name.

| Skill Aliases | Standard Skill |
|---|---|
| Vue3, Vue.js | vue |
| sklearn, scikit-learn | scikit-learn |
| Postgres, PostgreSQL | postgresql |
| JS, JavaScript | javascript |
| TS, TypeScript | typescript |
| Py, Python | python |
| React.js, ReactJS | react |
| Node, Node.js | nodejs |
| K8s, Kubernetes | kubernetes |
| Amazon Web Services, AWS | aws |

### Skill Categories

- **Mandatory skills:** Skills required for the job.
- **Preferred skills:** Additional skills that improve the match.

Mandatory skills will receive more weight in the final score.

## 3. Explainable API JSON Contract

The Week 3 FastAPI endpoint will return a response like this:

```json
{
  "score": 80,
  "matched_required": ["python", "sql"],
  "missing_required": ["aws"],
  "score_breakdown": {
    "required_skills": 60,
    "preferred_skills": 20
  },
  "model_version": "v1.0",
  "upskilling_tip": "Learn AWS to improve your match."
}
```

The response explains the candidate's match score, matched skills, missing skills, and recommended improvements.

## 4. Anti-Leakage, Fairness and Fallback Policy

### Data Leakage Prevention

Historical applications will be split chronologically:

- January–April: Training
- May: Validation
- June: Testing

This prevents future information from leaking into training data.

### Fairness Policy

The following attributes will be excluded from scoring:

- Gender
- Age
- Religion
- University name
- City stereotypes
- Marital status

Only job-related skills and qualifications will be considered.

### Fallback Policy

- If the embedding model fails, use deterministic skill matching.
- If AI services fail, continue using rule-based scoring.
- Return explainable results even when the embedding service is unavailable.

## Conclusion

The proposed system combines fast retrieval, explainable ranking, skill normalization, and fairness protections. It is designed to support 50,000 candidates and 5,000 active jobs with a target p95 latency below 150 ms.
