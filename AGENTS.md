# Repository Guidelines

## Project Structure & Module Organization

This repository contains a small Flask geography quiz. `app.py` is the development entry point; `geogame/` holds the app factory, routes, question configuration, in-memory game state, and distance utility. Jinja templates live in the top-level `templates/` directory: `index.html`, `play.html`, and the master login/control pages. There is no separate static asset directory; page styling and browser JavaScript are currently included in templates.

## Build, Test, and Development Commands

Use Python 3 and install the sole dependency in an isolated environment:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

The last command starts the development server on port 5000 and binds to all interfaces, allowing phones on the same network to connect. Set `GEOGAME_MASTER_PASSWORD` before starting to override the default master password. There is no build step or configured test runner in this repository; manually check the home page, team flow, master controls, answer submission, and grading after changes.

## Coding Style & Naming Conventions

Follow the existing Python style: four-space indentation, `snake_case` for functions and variables, and descriptive module names. Keep HTTP handlers in `geogame/routes.py`, question data and environment configuration in `geogame/config.py`, and pure calculations in `geogame/utils.py`. Use clear route and template names that match their page or API purpose. No formatter or linter is configured.

## Testing Guidelines

No automated tests or coverage requirements are present. For behavior changes, exercise the affected route in the running app and verify both successful and invalid/unauthorized requests where relevant. If adding tests, place them in a `tests/` directory and use pytest-style `test_*.py` names; add the test dependency and documented invocation at that time.

## Commit & Pull Request Guidelines

The Git history currently contains only the initial commit, so no established commit format can be inferred. Use short imperative commit subjects, such as `Validate answer coordinates`. Pull requests should explain the user-visible change, note manual checks performed, and include screenshots for template or UI changes. Link related issues when applicable.

## Security & Configuration

Do not commit passwords or production secrets. `GEOGAME_MASTER_PASSWORD` is the supported password override; the Flask session secret is currently a development placeholder in `geogame/__init__.py` and must be replaced with a secure environment-provided value before production use.
