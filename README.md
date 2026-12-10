# bugdrill demo: tinybank

A small banking service used to show [bugdrill](https://github.com/gogul-1/bugdrill) on real pull requests. Open the **Pull requests** tab and read the bugdrill comment on each:

| PR | What it shows |
|---|---|
| **Add transfers** | A feature written by an AI agent with its own tests. All green, yet bugdrill proves which real bugs they'd miss and suggests verified tests. |
| **Fix flaky CI** | A PR that gets CI green by loosening an assertion and skipping a test. bugdrill flags each weakened test. |
| **Add monthly interest** | A well-tested feature. bugdrill finds nothing to complain about: no false alarms. |

**Dashboard:** every run is saved, and the page at https://gogul-1.github.io/bugdrill-demo/ shows all pull requests, the weakest tests and every proposed fix.

The workflow is in `.github/workflows/bugdrill.yml`.
