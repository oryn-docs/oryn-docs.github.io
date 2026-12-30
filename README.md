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
- The page with all nodes of graphs is made from `tools/nodes.json`, the `nodes` that the agent tool `get_graph_nodes` returns.
- `tools/agent_files.py` makes `llms.txt`, `agents.txt`, `robots.txt` and each page as Markdown while the site is built. A `description:` at the top of a page is what `llms.txt` says about it.
- Pictures: take them at full size, save them as lossless WebP, crop them to what the text is about, and give their width in the page as pixels / the scaling of the screen (such as 1.25). Then text in them is sharp. No private folders in them, please.
- `python tools/check_examples.py` checks the code in the pages.
