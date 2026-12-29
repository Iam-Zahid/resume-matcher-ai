# Golden Evaluation Set - Relevance Rubric

## Purpose

This rubric assigns a relevance score to each resume-job pair.
The score measures how well a candidate matches the job requirements.

## Score 3 - Ideal Match

The candidate has most or all important required skills.
The candidate has relevant project or professional experience.
The resume clearly demonstrates the main responsibilities of the role.

## Score 2 - Strong Match

The candidate has the main technical skills required for the role.
One important skill or some relevant experience may be missing.
The candidate could perform the role with limited training.

## Score 1 - Adjacent Match

The candidate has some related skills but misses important
requirements for the role.
The candidate's experience is related but does not directly match
the job's main responsibilities.

## Score 0 - Not Relevant

The candidate does not have the core technical skills required.
The resume may have a similar job title but uses a different
technology stack or belongs to a different role family.

## Boundary Rules

1. Score 3 requires strong evidence of the core skills and relevant
   practical experience.
2. Score 2 requires the main core skills but allows one important gap.
3. Score 1 is for partial or transferable skills without the main
   required skill combination.
4. Score 0 is for no meaningful match with the core requirements.
5. Job titles alone must never determine the score.
6. Only skills and experience written in the resume can be considered.
7. Do not assume that a candidate knows a skill that is not mentioned.
8. A similar title with an unrelated technology stack is a hard negative.

## Example

Job: Junior Python Backend Developer

Required skills: Python, FastAPI, SQL, Pytest

- Score 3: Python, FastAPI, SQL, Pytest and a deployed REST API project.
- Score 2: Python, SQL, Flask or Django, but no FastAPI.
- Score 1: Python, Pandas and NumPy, but no backend or API experience.
- Score 0: Java, Spring Boot and Oracle, with no Python experience.

## Reviewer Agreement

Two reviewers should independently score the same resume-job pairs.
They should use the boundary rules above and discuss disagreements
before finalizing the labels.

Target agreement: at least 85%.