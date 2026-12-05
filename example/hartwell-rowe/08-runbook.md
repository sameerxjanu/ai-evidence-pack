# 8. Runbook

> Synthetic example. Hartwell & Rowe LLP is fictional. Figures marked *from the run* come from `eval.json`; everything else describes the reference test setup, not a live deployment.

## Restart

`./run-in-docker.sh` in permission-aware-search builds and starts the container. Healthy when the sample questions print answers and the egress check reports `blocked: true`.

## Restore a backup

The documents and permissions are plain files (`data/law/docs/*.md`, `data/law/firm.json`) kept in version control. Restore by checking out the last good commit and restarting.

## Change a prompt

The prompt is `SYSTEM_PROMPT` in `pasearch/pipeline.py`. After any change, re-run the private-ai-eval law set and compare sections 2, 3 and 4 with this pack before release.

## Remove a user's access

Edit the user's `groups`, `matters` and `classes` in `firm.json`. `firm.json` is read each time the program starts, so restart after the change. The next answer follows the new permissions.
