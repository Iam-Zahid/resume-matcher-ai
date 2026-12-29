
# Golden Evaluation Set Manifest

## Dataset Information

- Dataset name: Resume Matcher Golden Evaluation Set
- Version: 1.0.0
- Total pairs: 120
- Role families: AI/ML, Backend, Frontend, Data
- Relevance scores: 0, 1, 2, 3
- Hard negatives: 28 (23.3%)
- Dataset format: JSON
- Dataset location: data/golden_eval.json

## Dataset Composition

Each role family contains 30 resume-job pairs.

The dataset includes:
- Fresh graduate candidates
- Experienced candidates
- Short resumes
- Long resumes
- Ideal matches
- Strong matches
- Adjacent matches
- Hard negatives

## Frozen Benchmark Policy

Version 1.0.0 is the initial benchmark version.

After human review and approval, the dataset must remain unchanged
during model training and hyperparameter tuning.

Any modification to the dataset requires:
1. A new dataset version.
2. A new SHA-256 checksum.
3. Updated documentation.
4. A record of the reason for the change.

## Anti-Leakage Policy

The golden evaluation dataset is reserved for final evaluation.

It must not be used for:
- Training the ranking model.
- Selecting model features.
- Tuning hyperparameters.
- Adjusting ranking weights based on evaluation results.

Training and tuning datasets must remain separate.

The final benchmark should only be evaluated after the model
configuration has been finalized.

## Integrity Verification

Checksum algorithm: SHA-256

Checksum file: data/golden_eval.sha256

Verify using PowerShell:

Get-FileHash data/golden_eval.json -Algorithm SHA256

The calculated hash must match the saved checksum.

## Review Policy

Two reviewers should independently assign relevance labels
using docs/golden_eval_rubric.md.

Disagreements should be discussed and resolved before the
dataset is declared final.

Target reviewer agreement: at least 85%.
