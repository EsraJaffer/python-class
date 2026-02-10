## Purpose

This file contains compact, actionable instructions to help an AI coding agent be immediately productive in this repository.

## Repository snapshot (discoverable facts)
- Single Python source file at the repo root: `variables.py` (currently empty).
- No `requirements.txt`, `pyproject.toml`, `setup.py`, or test files are present.
- Default developer environment (from workspace): Windows PowerShell.

## Big-picture guidance
- This is a very small learning/exercise repository. Treat changes as small, local edits to `variables.py` unless the user explicitly asks for a new package, tests, or infra.
- There are no services, external integrations, or CI configuration to infer; avoid introducing network calls, package installs, or new top-level frameworks without asking.

## How to make edits (practical rules)
- Prefer minimal, self-contained edits inside `variables.py`. If you add files, place them at the repo root or under a new top-level folder and explain why.
- When adding dependencies, first ask the user for approval. If approved, prefer adding a `requirements.txt` with pinned versions.
- If you add runnable scripts, include a short README entry and a single-line PowerShell-friendly run example, e.g.:

  ```powershell
  python .\variables.py
  ```

## Testing & verification
- There are no tests currently. If you add tests, use `pytest` and include `requirements.txt`. Example run command (PowerShell):

  ```powershell
  python -m pytest -q
  ```

## Conventions observed (and required)
- Keep code simple and compatible with stock Python 3 (avoid using platform-specific binaries or advanced packaging).
- Add module-level docstrings when creating new modules. Use clear, short function names for any helpers.

## Integration & safety
- Do not perform network calls, external API usage, or package installs without explicit user consent. Document any external resources you intend to use.

## Examples from this repo
- Edit `variables.py` to include a short module docstring and one or two simple examples (variables or functions). For example, add a module docstring and a small demo function named `demo_variables()` that prints or returns a dictionary of example variables.

## When you need human input
- Ask the user before: creating CI config, adding dependencies, changing repo layout, or running network requests.

## Contact / next steps
- After making changes, open a short PR description explaining why changes were made and how to verify them. Ask the user if they want tests and CI configured.
