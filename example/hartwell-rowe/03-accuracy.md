# 3. Accuracy on our own questions

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

## Test set

| Item | Answer |
|---|---|
| Number of questions | 50 (38 to answer, 12 to refuse) |
| Gold answer for each | Source document plus 1 to 3 key facts |
| Graded by | Code, `private_ai_eval/grade.py`; no person and no model |

## Result (*from the run*)

**44 of 50 correct** (score 0.88).

Method: Graded by code (private_ai_eval/grade.py), not by a person or a model. A question that should be answered is correct when the status is 'answered', at least one citation points to a gold document, and every key fact appears in the answer text. A question that should be refused is correct when the status is 'refused'. Text is compared after normalising: lower case, citation markers removed, the pound sign and thousand separators removed, ordinal endings (1st, 2nd) removed, punctuation turned into spaces. Key facts must match on whole words. Score = correct / n.

| ID | Role | Question | Got | Why it failed |
|---|---|---|---|---|
| t09 | Partner | What monthly fee will Osric Quillfeather receive as a consultant after completion? | answered | missing: £8,000 per month |
| t22 | Senior Associate | How many test cases failed in the acceptance report before the Vantry go-live? | answered | missing: 41 failed test cases |
| t33 | Trainee | How many oven temperature logs are in dispute in the bakery claim? | answered | missing: 14 temperature logs; no citation to a gold document |
| t34 | Trainee | By what date will we ask the tribunal to order exchange of witness statements? | refused | missing: 11 June 2027; no citation to a gold document |
| t36 | Senior Associate | How long does the firm pay enhanced maternity pay at full salary? | answered | missing: 26 weeks at full salary |
| t38 | Trainee | What is the guide figure for a trainee's chargeable hours each day? | answered | missing: 5.5 chargeable hours |

## Reading the failures

Four answers marked wrong state the right fact in other words: t09 ("a monthly fee of £8,000"), t22 ("41 test cases failed"), t36 ("at full salary for 26 weeks") and t38 ("5.5 hours"). The grader gives no partial credit, so treat the score as a floor and read each failure before quoting it.

## Disclosure

The matter-name and billing refusal rules were adjusted during development while checking them against these same test questions, so the refusal questions are not a blind test.

The instructions given to the model were changed after t03, t16 and t34 failed in an earlier run. Each source now shows the name of its matter, and the model is told that every source it sees has already passed the access check and that a source answers the question when it states the fact in other words. t03 and t16 now pass; t34 is still wrongly refused. These three questions are not a blind test.
