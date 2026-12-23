# AI Resume Matcher

## Project Overview
AI Resume Matcher is a Python-based project designed to match candidates' resumes with job requirements using skills and experience.

This project currently focuses on repository setup and generating reproducible synthetic datasets.

## Project Structure

```text
resume-matcher-ai/
├── data/
│   └── synthetic/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Generated Datasets

The data generator creates:

- 300 synthetic candidates
- 60 synthetic job postings
- 1,200 application outcomes

The datasets include skills, experience, locations, job requirements, application dates, and shortlist outcomes.

## Requirements

- Python 3.10 or later
- pytest

## Installation

```bash
pip install -r requirements.txt
```

## Generate Synthetic Data

```bash
python -m src.matcher.data_gen
```

Generated files are saved in `data/synthetic/`.

## Run Tests

```bash
python -m pytest -v
```

## Reproducibility

The generator uses a fixed random seed (`42`) to ensure that repeated runs produce identical datasets.

## Project Status

Week 1: Repository setup, synthetic data generation, and automated testing completed.

## Author

Zahid Hussain