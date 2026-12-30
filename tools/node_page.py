"""Makes the page scripting/nodes.md, with all nodes of graphs, from nodes.json.

mkdocs calls on_files() by itself. After a change to the engine, put the "nodes" of its agent tool get_graph_nodes here again.
"""
import json
from pathlib import Path

HEAD = """---
description: All nodes of graphs, with their inputs, outputs and names in files.
---

# All nodes

What there is to draw [scripts as graphs](graphs.md) with. The editor finds these by their names and explanations when you right-click in a graph.
The name in small letters is the `kind` in the file. A value behind an input is what it is without a line; those marked with \\* have no dot, so that they can only be set.
"""
IS = {"event": "Says when something happens.", "action": "Does something.", "value": "Works out a value."}


def pin(text):
    name, _, rest = text.partition(": ")
    rest, _, choices = rest.partition("; one of ")
    fixed = rest.endswith(" (value only)")
    kind, _, value = rest.removesuffix(" (value only)").partition(" = ")
    star = "\\*" if fixed else ""
    out = f"`{name}`{star} " + ("object" if kind == "entity" else kind)
    if choices:
        return out + ": " + ", ".join(f"`{c}`" for c in choices.split(", "))
    return out + (f" = {value}" if value == "this object" else f" = `{value}`" if value and value != '""' else "")


def cell(pins):
    return "<br>".join(pin(p) for p in pins if not p.endswith(": flow") or p[:-6] not in ("do", "then")).replace("|", "\\|")


def on_files(files, config):
    from mkdocs.structure.files import File
    text = HEAD
    for category, nodes in json.loads(Path(__file__).with_name("nodes.json").read_text(encoding="utf-8")).items():
        text += f"\n## {category}\n\n| Node | Inputs | Outputs | |\n|---|---|---|---|\n"
        for kind, n in nodes.items():
            about = n.get("help") or IS[n["is"]]
            text += f"| **{n['title']}**<br>`{kind}` | {cell(n.get('in', []))} | {cell(n.get('out', []))} | {about.replace('|', chr(92) + '|')} |\n"
    files.append(File.generated(config, "scripting/nodes.md", content=text))
    return files
