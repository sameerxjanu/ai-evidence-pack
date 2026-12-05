# 3. Accuracy on our own questions

## Test set

| Item | Answer |
|---|---|
| Number of questions | |
| Written by | [the people who know the documents] |
| Gold answer for each | [source document plus the key facts that must appear] |
| Refusal questions included | [number] |

## Scoring method

[State it exactly. For private-ai-eval: an answer is correct when it cites a gold document and contains every key fact; a refusal question is correct when the system refuses. Graded by code, with no person and no model in the loop.]

## Result

[Paste from `python3 tools/eval_to_markdown.py eval.json --section accuracy --firm firm.json`.]

## Failures

List every failed question, not only a score. For each, say whether it is a retrieval miss, a wrong answer, a correct answer the grader could not match, or a wrong refusal.

## Disclosure

[Any rule, prompt or setting changed after seeing results on this same test set. If none, say "none".]
