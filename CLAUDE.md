# Tool library

**CI folders:** a new top-level folder starts every area's CI. If only one area needs it,
exclude it in the other areas' `ci-*.yml` files, in the filters of `cd-develop.yml` and, unless the
folder belongs to the frontend, in the `git diff` excludes of the test step in `ci-frontend.yml`.
Invoke `ci-pipeline-design` before editing a workflow.
