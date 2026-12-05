# 7. Sub-processors and data retention

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

## Sub-processors (test run)

| Sub-processor | What it handles | Note |
|---|---|---|
| GitHub (Actions runner and repository) | The synthetic documents, the test questions and the results | Only synthetic data was used. A live deployment on the firm's own servers would not need it |

No model API provider: the models run inside the container.

## Retention

| Data | Where | Kept for |
|---|---|---|
| Synthetic documents and results | Git repository | For the life of the repository |
| Live deployment | | [To be completed before go-live] |
