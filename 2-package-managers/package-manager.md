uv is a modern replacement that completely supersedes pip. Think of it exactly like the difference between standard legacy npm and modern pnpm.

## uv vs pip

| Feature          | pip                                     | uv                                             |
| ---------------- | --------------------------------------- | ---------------------------------------------- |
| Speed            | Slow (downloads things sequentially)    | 10x–100x faster (written in Rust)              |
| Caching          | Basic (re-downloads files often)        | Global content-addressable storage (like pnpm) |
| Lockfiles        | No (requires hacky pip freeze)          | Yes (generates a native `uv.lock`)             |
| Python Installer | No (requires external tools like pyenv) | Yes (installs Python versions automatically)   |
| Scope            | Just an installer                       | An all-in-one project manager                  |

## How they interact under the hood

### 1. uv includes a drop-in pip replacement

uv is so fast that developers use it to run legacy pip commands. If you run `uv pip install requests`, it will execute the exact same installation task as `pip install requests` but finishes it in milliseconds.

### 2. uv handles the entire ecosystem

While pip only knows how to install packages into an environment, uv manages

- Your Python engine (e.g., fetching Python 3.12 or 3.13)
- Your virtual environments (isolating project dependencies)
- Your project state (the modern `pyproject.toml` workflow)

Do not waste your time using raw pip in 2026. Stick entirely to uv for your new structured learning project.
