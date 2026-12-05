# 1. Where it runs and what leaves the boundary

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

## Hosting (the test run)

| Item | Answer |
|---|---|
| Hosting | One Docker container on a GitHub Actions `ubuntu-latest` runner |
| Network | Container started with `--network none`: no network interface except loopback |
| Model server | Ollama inside the same container, on `127.0.0.1` |
| Who operates it | The firm's IT team |

## Data flow

```
docs/*.md -> corpus (numbered paragraphs) -> BM25 + embedding index      all inside one container
                                                  |
question + user id -> access check -> search of allowed documents only -> model (Ollama, loopback) -> answer + citations
                          |
                   refusal (model never called)
```

Nothing in the chain uses a network connection. The models are downloaded when the image is built, before the run starts.

## What leaves the boundary

| Data | Leaves? | Why |
|---|---|---|
| Documents | No | The container has no network |
| Questions | No | As above |
| Answers | Only as the run's output files, copied out by the runner after the container stops | For grading |

## Network egress test (*from the run*)

**Outbound access: blocked** (tested at 2026-12-05T20:25:36Z).

| Probe | Target | Result | Exact error |
|---|---|---|---|
| https | https://api.openai.com | blocked | gaierror: [Errno -3] Temporary failure in name resolution |
| tcp | 1.1.1.1:443 | blocked | OSError: [Errno 101] Network is unreachable |
