# Agent notes

Read the [README](README.md) first: it describes the recipe format, the
conventions checked by the tests, and the checks to run before a pull request.

Easy to forget when editing a recipe:

- Never invent a recipe. Each one comes from the family or from a source we
  actually cook from, credited on the page. When something in a source is
  unclear, missing or looks wrong (quantities, times, steps, a changed dose),
  ask the cook instead of guessing.
- Update `date_modified` in the front matter to today's date (`YYYY-MM-DD`,
  quoted like the other dates) on every change to a recipe file, however small.
  CI fails if it is older than the last commit that touched the file.
- `tests/test_recipe_conventions.py` skips that check in a shallow clone. Run
  `git fetch --unshallow` first, otherwise the tests can pass locally and fail
  in CI.
- Before pushing, run the checks listed in the pull request template:
  `uv run python -m unittest discover -s tests`,
  `npx prettier --check '**/*.{yml,md}'` and
  `uv run zensical build --clean -f zensical.toml`.
