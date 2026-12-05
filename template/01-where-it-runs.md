# 1. Where it runs and what leaves the boundary

## Hosting

| Item | Answer |
|---|---|
| Hosting | [your cloud account / dedicated server / on-premises] |
| Region or site | [region or address of the data centre] |
| Who operates it | [team or supplier] |
| Network | [VPC, subnet, firewall rules; is outbound internet access allowed?] |

## Data flow

Draw every place a document, question or answer travels. A text diagram is enough:

```
[source system] -> [ingestion job] -> [index / vector store] -> [retrieval + access check] -> [model] -> [user]
                                                                         |
                                                                    [question and answer log]
```

For each arrow, say where it runs and whether it crosses your boundary.

## What leaves the boundary

| Data | Leaves? | To whom | Why |
|---|---|---|---|
| Documents | [yes / no] | | |
| Questions | [yes / no] | | |
| Answers | [yes / no] | | |
| Logs and telemetry | [yes / no] | | |

## Network egress test

Test from inside the environment that runs the model. Try at least two routes out (a named host that needs DNS, and a raw IP address that does not) and record the exact error text. A TLS error or an HTTP reply means a server was reached, and a timeout proves nothing; only a DNS failure, a refused connection or an unreachable network shows a block.

| Probe | Target | Result | Exact error | Date |
|---|---|---|---|---|
| HTTPS | [a public AI API] | | | |
| TCP | [a public IP:port] | | | |

If you used private-ai-eval, `python3 tools/eval_to_markdown.py eval.json --section egress` prints this table.
