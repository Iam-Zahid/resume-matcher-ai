# Golden Evaluation Set - Evaluation Slices

## Dataset Version

Version: 1.0.0

Dataset: Golden Evaluation Set

Purpose: Evaluate the Week 3 hybrid ranker against the keyword baseline.

## Role Families

The dataset contains four role families:

1. AI/ML
2. Backend Development
3. Frontend Development
4. Data Engineering and Analytics

Each role family should contain 30 resume-job pairs.

## Experience Slices

Candidates are divided into:

- Fresh Graduates: 0 years of professional experience.
- Experienced: More than 0 years of professional experience.

Fresh graduate resumes include limited work experience and may
include academic projects, coursework, and personal projects.

## Resume Length Slices

- Short: Up to 100 words.
- Long: More than 100 words.

## Relevance Slices

Each pair receives a relevance score:

- 3: Ideal match
- 2: Strong match
- 1: Adjacent match
- 0: Not relevant

At least 20% of the dataset must contain hard negatives.

## Hard Negatives

Hard negatives are resumes that appear relevant because of a
similar job title but do not have the required technical stack.

Example:

A Java Spring Boot developer applying for a Python FastAPI role.

## Data Separation and Leakage Prevention

The Golden Evaluation Set is reserved for final evaluation.

It must not be used to train the ranking model or tune its parameters.

Training and tuning data must remain separate.

The final holdout should only be used for evaluation after the
model and ranking configuration have been finalized.

## Versioning and Integrity

The dataset version must be updated whenever its contents change.

A SHA-256 checksum must be generated and stored alongside the
dataset.

The checksum can be used to verify that the frozen dataset has
not been modified.