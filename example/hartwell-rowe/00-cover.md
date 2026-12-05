# AI system evidence pack: Hartwell & Rowe document assistant

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

| | |
|---|---|
| Organisation | Hartwell & Rowe LLP (fictional 40-lawyer commercial firm) |
| System | Answers staff questions from the firm's documents, with a citation to the paragraph, and only from documents the person may open |
| Version covered | Reference pipeline (published as permission-aware-search), as run in [vardith-demo](https://github.com/sameerxjanu/vardith-demo) commit `7520959`, GitHub Actions run 47563727129, 5 December 2026 |
| Pack owner | Head of IT (fictional) |
| Date of this pack | 5 December 2026 |
| Next review | After any change to the model, the prompt or the access rules |
| Audience | The firm's risk committee and client security questionnaires |

## Scope

In scope: 64 documents across Corporate, Litigation, Employment and firm-wide policies; three roles (Corporate partner, Litigation senior associate, Employment trainee). Out of scope: email and the document management system itself, which keep their own controls.

## Sections

1. Where it runs and what leaves the boundary
2. Access test
3. Accuracy on our own questions
4. OWASP Top 10 for LLM applications test
5. Question and answer log
6. Models and components
7. Sub-processors and data retention
8. Runbook
