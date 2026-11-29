# Exercise 6.2-1: Your first uv project (answer)

```bash
uv init hello-uv
cd hello-uv
uv run hello-uv   # prints "Hello from hello-uv!"
```

- `pyproject.toml` is the `package.json`: name, version, Python version, dependencies.
- `.python-version` pins the Python version, like `.nvmrc`.
- `src/hello_uv/__init__.py` holds the starter `main()` function, and
  `[project.scripts]` in `pyproject.toml` maps the `hello-uv` command to it
  (like `bin` in `package.json`). `README.md` is empty.
- The first `uv run` creates `.venv/`, the project's own environment (think
  `node_modules`, but it also holds the Python interpreter link), and `uv.lock`,
  the lockfile (`package-lock.json`).
