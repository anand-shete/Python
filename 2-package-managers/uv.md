uv is a revolutionary, lightning-fast Python package and project manager written in Rust. It was created by a company named Astral to fix everything that makes standard Python dependency management annoying.

## Project Management

| Command           | Description                                                |
| ----------------- | ---------------------------------------------------------- |
| `uv init`         | Initialize new python project and `pyproject.toml`         |
| `uv venv`         | Explicitly spawns a standalone `.venv` workspace directory |
| `uv run <script>` | Run python file or package script                          |

## Install & Manage Packages

| Command              | Description                                                   |
| -------------------- | ------------------------------------------------------------- |
| `uv pip compile`     | Generate `uv.lock` file from `requirements.txt`               |
| `uv sync`            | Install all project dependencies locking environment state    |
| `uv sync --frozen`   | Install exactly what is in the lockfile (CI)                  |
| `uv add <pkg>`       | Download `<pkg>` and appends to `pyproject.toml` dependencies |
| `uv add --dev <pkg>` | Add the package to your development dependency group          |
| `uv remove <pkg>`    | Delete <pkg> from `pyproject.toml` and environment            |

## Inspection & Maintenance

| Command             | Description                                                             |
| ------------------- | ----------------------------------------------------------------------- |
| `uv pip list`       | List flat list of top-level installed environment packages              |
| `uv tree`           | Display a clean, visual nested dependency tree using `pyproject.toml`   |
| `uv lock`           | Create `uv.lock` file from existing `pyproject.toml`                    |
| `uv lock --upgrade` | Update lockfile packages safely according to semver requirements        |
| `uv pip check`      | Scan and verifies that the current environment has compatible packages  |
| `uv cache clean`    | Remove unused cached packages and build artifacts to free up disk space |

## Utility

| Command                  | Description                                                                                |
| ------------------------ | ------------------------------------------------------------------------------------------ |
| `uvx <cmd>`              | Executes a tool where the command matches the package name eg. `uvx ruff`                  |
| `uvx --with <pkg> <cmd>` | Executes a command when its package name is different eg. `uvx --with django django-admin` |
| `uvx --from <pkg> <cmd>` | Executes a command when its package name is different eg. `uvx --with django django-admin` |

## Global CLI Tools

| Command                   | Description                                       |
| ------------------------- | ------------------------------------------------- |
| `uv tool install <pkg>`   | Install global packages                           |
| `uv tool list`            | Lists global executable packages                  |
| `uv tool upgrade --all`   | Upgrades all globally packages to latest versions |
| `uv tool uninstall <pkg>` | Removes a globally installed tool                 |

## Python Version Management

| Command                  | Description                                                       |
| ------------------------ | ----------------------------------------------------------------- |
| `uv python install 3.12` | Install sandboxed version of Python at `~/.local/share/uv/python` |
| `uv python list`         | Lists all Python versions discoverable on your machine            |
| `uv python pin 3.12`     | Locks current project dir to a specific Python version            |

## Migrate existing project to uv

1. Initialize the modern pyproject.toml layout (without overwriting your files)

```sh
uv init --bare
```

2. Automatically import `requirements.txt` deps into the new setup

```sh
uv add -r requirements.txt
```

3. Clean up and delete the old legacy file

```sh
rm requirements.txt
```
