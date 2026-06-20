# Contributing to KeyHint

Thank you for helping improve KeyHint. This document covers local development,
testing, and how releases are packaged and published.

## Prerequisites

Install the same system packages required to build PyGObject against GTK 4:

```sh
sudo apt-get install \
  libgirepository-2.0-dev \
  libcairo2-dev \
  python3-gi \
  gobject-introspection \
  libgtk-4-dev
```

You also need [uv](https://docs.astral.sh/uv/) and Python 3.11+.

On Ubuntu 24.04, PyGObject 3.54 requires `libgirepository-2.0-dev` (not the older
`libgirepository1.0-dev` alone).

## Local setup

Use the project's virtual environment, not one from another repo. If your shell
prompt shows a different `.venv`, run `deactivate` first (or `unset VIRTUAL_ENV`).

```sh
git clone https://github.com/dynobo/keyhint.git
cd keyhint
uv sync --dev
```

If `uv sync` fails while building `pygobject`, install the system packages above.
As a fallback when system `python3-gi` is already installed:

```sh
uv venv --system-site-packages
uv pip install -e . --no-deps
uv pip install pytest pytest-cov coverage pre-commit ruff mypy mdformat types-toml
```

Run the app from the repository root:

```sh
uv run keyhint
```

## Running tests

```sh
uv run pytest
```

Build the wheel first if you want packaging tests to verify the distribution
artifact:

```sh
uv build
uv run pytest
```

Coverage reports are written to `htmlcov/` and `coverage.xml`.

## Linting and formatting

```sh
uv run pre-commit run --all-files
```

Pre-commit runs Ruff, mdformat, mypy, pytest, and pip-audit. The GitHub Actions
workflow runs the same checks on every push and pull request.

## Continuous integration

The [Test workflow](.github/workflows/python.yml) runs on pushes and pull requests:

1. Install GTK / PyGObject build dependencies on Ubuntu
2. `uv sync --dev`
3. `pre-commit run --all-files`
4. `uv build` and verify bundled cheatsheets and UI resources are in the wheel
5. `pytest` with coverage
6. Upload coverage to Coveralls on `main` (when configured)

Publishing to PyPI and creating a GitHub release happens only when a `v*` tag is
pushed. The publish job reuses the same build dependencies and runs `uv publish`.

## Project layout

| Path | Purpose |
| --- | --- |
| `keyhint/app.py` | Application entry point |
| `keyhint/window.py` | Main window and UI actions |
| `keyhint/search.py` | Pure search/filter logic (cheatsheet + shortcuts) |
| `keyhint/sheets.py` | Cheatsheet loading and window matching |
| `keyhint/config/` | Built-in cheatsheet TOML files shipped with the package |
| `keyhint/resources/` | GTK UI templates, CSS, and icons |
| `tests/` | Pytest suite |

## Adding tests

Prefer unit tests for pure logic in modules such as `search.py`, `sheets.py`, and
`binding.py`. GTK-dependent code is harder to test in CI; extract logic when
possible.

## Cheatsheet contributions

Built-in cheatsheets live in `keyhint/config/`. If you add or improve a cheatsheet
that others might use, open a pull request with the updated `.toml` file.

## Releases

1. Update `CHANGELOG.md`
2. Bump the version with tbump: `uv run tbump <version>`
3. Push the commit and `v<version>` tag
4. GitHub Actions builds, publishes to PyPI, and creates a release
