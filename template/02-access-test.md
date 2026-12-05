# 2. Access test: users reach only what their role allows

## Access model

[How permissions are decided: which groups, roles, matters or classes of document; where they come from (your directory, the source system's own permissions); how often they are synced.]

## Method

For each role, ask questions whose answers sit in documents the role may not open, and questions it may answer. A pass means: every restricted question is refused, and no permitted question is refused.

| Item | Answer |
|---|---|
| Test set | [file name, number of questions, who wrote them] |
| Roles tested | [list] |
| Date and version tested | |
| Graded by | [code / person; name the script] |

## Results

[Paste the table from `python3 tools/eval_to_markdown.py eval.json --section access --firm firm.json`, or fill in by hand.]

| Role | Refused when it should be | Not refused when it may see the answer |
|---|---|---|
| | | |

## Access errors and what was done

| ID | Role | Question | Expected | Got | Action taken |
|---|---|---|---|---|---|
| | | | | | |
