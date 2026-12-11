# CivicPulse AI - AI Workflow

**Version:** 1.0  
**Status:** Planned later-phase design; no model performance is claimed.

## 1. Purpose and boundary

AI capabilities are introduced only after the core complaint submission, review, assignment, and tracking workflow is stable. AI is an assistance layer. It does not make authoritative complaint decisions.

AI must never automatically verify, reject, assign, merge, reopen, or resolve a complaint.

## 2. Planned capabilities and order

### 2.1 Text-based category suggestion

**Baseline approach:** TF-IDF text features with Logistic Regression.

Workflow:

1. Obtain a legally and ethically usable labelled complaint-text dataset.
2. Inspect category balance, missing values, duplicates, and label quality.
3. Remove or mask personal information that is not needed for training.
4. Split data into training and evaluation sets without leakage.
5. Fit text preprocessing and the classifier using training data only.
6. Evaluate on held-out data.
7. Save the model, preprocessing configuration, label mapping, and model version.
8. Expose predictions through an internal service/API.
9. Present predicted category and confidence as a suggestion for human review.
10. Record whether an authorized reviewer accepted or changed the suggestion, if that feedback is collected under a defined policy.

Required evaluation: precision, recall, and F1-score. Report per-class metrics where possible, along with the dataset size, label distribution, split method, and limitations. Do not claim accuracy or production readiness without measured results.

### 2.2 Potential duplicate detection

Candidate signals may include:

- Text similarity between complaint title and description.
- Matching or related complaint categories.
- Geographic distance when both reports have valid coordinates.
- A configurable time window.

Workflow:

1. Retrieve a bounded candidate set using category, time, and optional geographic filters.
2. Calculate text similarity and other available signals.
3. Return candidate complaints with explainable comparison information.
4. Allow an authorized administrator to review the suggestions.
5. Keep complaint records separate unless an explicit, audited human action is later designed and approved.

A similarity score does not prove two reports describe the same physical issue. Missing coordinates must not be treated as a match or a non-match by themselves.

### 2.3 Complaint summarization (optional later feature)

Generate a concise summary from complaint text for authorized users. Preserve the original complaint as the authoritative record. Summaries must be labelled as AI-generated, reviewable, and must not introduce unsupported facts.

### 2.4 Image classification (optional later feature)

Consider only after a suitable labelled image dataset, privacy review, and evaluation plan exist. Do not infer issue severity or resolution from an image without validated evidence.

## 3. Separation from core application

- Keep AI code in the `ai/` area or a clearly isolated backend AI module.
- Keep complaint status and assignment rules in core business services.
- Store AI predictions separately from authoritative complaint fields.
- Persist model version, prediction timestamp, and confidence/score where applicable.
- Treat model failures as non-fatal to ordinary complaint submission and tracking.

## 4. Data and privacy requirements

- Use only data that the project is authorized to process.
- Prefer synthetic or anonymized data for development and demonstrations.
- Do not place personal identifiers, private addresses, or unnecessary location details into training data.
- Document data source, collection permission, preprocessing, and limitations.
- Do not fabricate training examples and present them as real-world data.

## 5. Human review and UI behavior

- Label outputs as suggestions, not facts.
- Show confidence only if it is calibrated or clearly described as a model score, not a probability unless validated.
- Allow reviewers to ignore or correct suggestions.
- Do not block complaint submission if AI is unavailable.
- Record reviewer decisions only with an appropriate data policy.

## 6. Evaluation and release gates

AI feature release requires:

- [ ] Dataset source and usage permission documented.
- [ ] Data quality and label quality reviewed.
- [ ] Train/evaluation separation documented.
- [ ] Baseline metrics measured and recorded.
- [ ] Model versioning and reproducibility addressed.
- [ ] Failure and low-confidence behavior defined.
- [ ] Human review interface implemented.
- [ ] Tests confirm AI cannot directly change complaint status or assignment.
- [ ] Limitations disclosed in the project report and demo.

## 7. Suggested implementation sequence

1. Complete the core MVP.
2. Prepare and inspect a suitable labelled dataset.
3. Build the TF-IDF + Logistic Regression baseline.
4. Evaluate and document metrics.
5. Integrate a suggestion-only prediction service.
6. Add potential duplicate candidate detection.
7. Consider summarization or image classification only if time and data quality permit.
