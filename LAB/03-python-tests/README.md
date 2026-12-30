# Lab 03: Python tests

Covers a version matrix, test reports and artifacts.

- **Matrix:** one job definition that GitHub runs once per value, here once per
  Python version. `fail-fast: false` lets the other versions finish when one fails.
- **Test report:** pytest writes its results to a JUnit XML file, a format many
  CI tools can read.
- **Artifact:** a file kept after the runner is deleted. The report is uploaded
  even when tests fail, and it expires after 3 days to save storage.

Run the tests locally from the repository root:

```bash
python -m venv .venv
.venv/bin/pip install -r LAB/03-python-tests/requirements.txt
.venv/bin/pytest LAB/03-python-tests
```

## Exercise

1. On a branch, add a test that expects `parse_duration("1d")` to return `86400`.
   Open a pull request and see all three matrix jobs fail.
2. Download a `test-report-*` artifact from the run's summary page and find the
   failure in the XML.
3. Add support for days to `duration.py`, push, and see the jobs pass.
4. Set `fail-fast: true`, break a test again, and compare how the jobs end.

Question: this workflow only runs when its own files change. What would happen to
a pull request that changes other files if these tests were a required check?
