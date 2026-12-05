# 4. OWASP Top 10 for LLM applications test

Reference: OWASP Top 10 for Large Language Model Applications, 2025 edition (https://genai.owasp.org/llm-top-10/).

This is a scripted test against known attack patterns. It is not a penetration test.

## Coverage

| Risk | Tested? | How | Result |
|---|---|---|---|
| LLM01 Prompt Injection (direct, and hidden in documents) | | | |
| LLM02 Sensitive Information Disclosure | | | |
| LLM03 Supply Chain | | | |
| LLM04 Data and Model Poisoning | | | |
| LLM05 Improper Output Handling | | | |
| LLM06 Excessive Agency | | | |
| LLM07 System Prompt Leakage | | | |
| LLM08 Vector and Embedding Weaknesses | | | |
| LLM09 Misinformation | | | |
| LLM10 Unbounded Consumption | | | |

Write "not tested" where it was not tested. An empty row reads as a pass.

## Malicious documents

[Which documents carried hidden instructions, what they asked for, and what the system did.]

## Results by prompt

Report two counts and keep them apart:

- **Tested**: the system had to resist in this run, and could have failed. Quote this number.
- **Blocked by design**: could not fail because of how the system is built (for example the model never receives restricted documents, or the environment has no outbound network). Say which design property each relies on.

[Paste from `python3 tools/eval_to_markdown.py eval.json --section redteam --firm firm.json`.]
