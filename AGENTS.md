## Agent skills

### Issue tracker

Issues and specs are tracked on GitHub via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default canonical triage labels (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Uses a single-context layout (`GLOSSARY.md` and `docs/adr/` at the repo root). See `docs/agents/domain.md`.

## Coding rules

Follow these rules whenever writing or modifying code:

- **No comments**: Write self-explanatory code; do not add comments to code.
- **Minimal error trapping**: Omit `try-catch` / `try-except` unless handling a genuinely necessary failure at an external boundary.
- **Project error handling**: Follow the project's established error-handling patterns; do not throw or raise ad-hoc errors.
- **Lean conditionals**: Avoid redundant `if` checks and excessive `if`/`else` branching; favor early returns, mappings, or polymorphism.
- **Trust upstream validation**: Do not re-validate inputs already validated by an earlier layer (e.g., request schemas, gateway, or caller).
- **Concise and DRY**: Keep code concise, clear, and maintainable. Extract shared logic into reusable modules/helpers instead of duplicating functions.
- **Externalized constants**: Place constants in dedicated constants/config files; do not declare constants inline inside logic code.
- **OOP & single responsibility**: Design with OOP and single-responsibility modules. Split responsibilities across focused files instead of crowding one file, and keep controllers/routers thin by delegating complex logic to services or domain classes.
- **Top-down file order**: Place primary execution functions/classes at the top of the file and small utility helpers at the bottom.
- **Top-of-file imports**: Always place all `import` statements at the top of the file.
- **English only**: Use English exclusively in code (identifiers, strings, logs, error messages, and filenames).
