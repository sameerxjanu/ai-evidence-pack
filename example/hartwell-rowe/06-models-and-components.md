# 6. Models and components

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

| Component | Name and version | Licence | Where it runs |
|---|---|---|---|
| Chat model | `qwen3:4b-instruct-2507-q4_K_M` | Apache-2.0 | In the container, on CPU |
| Embedding model | `nomic-embed-text:v1.5` | Apache-2.0 | In the container |
| Model server | Ollama 0.40.21 (`ollama/ollama` image pinned by digest) | MIT | In the container |
| Keyword search | `rank-bm25` 0.2.2 | Apache-2.0 | In the container |
| Application code | The access, retrieval and citation code now published as permission-aware-search | Apache-2.0 | In the container |
| Grader | private-ai-eval | Apache-2.0 | Outside the container, after the run |

Versions are pinned by tag in the Dockerfile; the base image is pinned by digest.
