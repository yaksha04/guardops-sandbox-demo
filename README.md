# GuardOps live Draft PR sandbox

This public repository is the sandbox target for the GuardOps proof of concept.
GuardOps (`yaksha04/guardops`) reads this repository, triages the failing CI log,
verifies a candidate patch in its sandbox, and, only after a human approval and
an OPA allow, opens a **draft** pull request here on a `guardops/<id>` branch.
GuardOps never writes to `main`.

## The seeded failure

`src/health.py` imports `requests`, but `requirements.txt` does not install it,
so the CI workflow fails with:

```
ModuleNotFoundError: No module named 'requests'
```

The expected GuardOps fix is to add `requests` to `requirements.txt` in a draft PR.

## Run the check locally

```bash
pip install -r requirements.txt
python -m pytest -q
```
