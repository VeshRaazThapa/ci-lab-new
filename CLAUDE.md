# Tool library

**CI folders:** a new top-level folder starts every area's CI. If only one area needs it,
exclude it from the other areas' filters in `ci.yml` and `cd-develop.yml` and, unless the
folder belongs to the frontend, in the `git diff` excludes of the test step in `ci-frontend.yml`.
Invoke `ci-pipeline-design` before editing a workflow.
