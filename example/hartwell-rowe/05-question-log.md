# 5. Question and answer log

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

| Item | Answer (test run) |
|---|---|
| What is logged | Role, question, documents retrieved and withheld with their scores, answer, citations, latency |
| Where it is stored | The run's output files (`answers.json` and a retrieval trace), kept with the test results |
| Who can read it | People with access to the repository that holds the results |
| Is it used to train models? | No. The models are used as downloaded |
| Live deployment | [To be completed before go-live: log location, readers, retention] |
