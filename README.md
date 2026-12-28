# Documentation of the Oryn engine

The website https://oryn-docs.github.io, made with [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/). The engine is at [AnthonyH26/Oryn](https://github.com/AnthonyH26/Oryn).

```powershell
py -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\mkdocs serve
```

- Pages are in `docs/`, their order in `mkdocs.yml`. A push to `main` publishes them.
- `examples/` has the scripts that the pages show, so that they can be run in the engine as they are.
- The reference of the script API is made from `tools/oryn.pyi`. After changes to the engine, copy its `Runtime/script/oryn.pyi` here.
- `python tools/check_examples.py` checks the code in the pages.
