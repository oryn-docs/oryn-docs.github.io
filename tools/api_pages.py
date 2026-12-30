"""Makes the pages under scripting/api from oryn.pyi, the description of the engine's Python module.

mkdocs calls on_files() by itself. After a change to the engine, copy Runtime/script/oryn.pyi here again.
"""
import ast
import re
from pathlib import Path

SOURCE = Path(__file__).with_name("oryn.pyi")
PAGES = {
    "script": ("Script", ["Script"], "The base class of all scripts. The engine calls these functions if your class has them; "
               "see [when functions are called](../events.md)."),
    "entity": ("Entity", ["Entity"], "An object in the world. `self.entity` is the one that a script belongs to."),
    "game": ("game", ["Game", "Task", "Environment", "Settings", "SavedGame", "Network", "NetworkPlayer"], "The running game: `from oryn import game`."),
    "input": ("input", ["Input"], "What the player does: `from oryn import input`. See [input](../input.md)."),
    "vec3": ("Vec3", ["Vec3"], "Positions, directions and colours."),
    "events": ("Events and hits", ["Event", "Hit"], "What event functions and `game.raycast()` tell you."),
}
SPECIAL = {"__add__": "a + b", "__sub__": "a - b", "__mul__": "a * 2", "__truediv__": "a / 2", "__neg__": "-a", "__getitem__": "a[0]", "__eq__": "a == b"}


class Source:
    def __init__(self):
        text = SOURCE.read_text(encoding="utf-8")
        # Older Pythons cannot read "type X = ..."; the shape of the file stays the same.
        text = re.sub(r"^type (\w+) = ", r"\1 = ", text, flags=re.M)
        self.lines = text.splitlines()
        self.classes = {n.name: n for n in ast.parse(text).body if isinstance(n, ast.ClassDef)}
        self.functions = {n.name: n for n in reversed(ast.parse(text).body) if isinstance(n, ast.FunctionDef)}
        self.types = {n.targets[0].id: ast.unparse(n.value) for n in ast.parse(text).body if isinstance(n, ast.Assign)}

    def comment(self, node):
        line = self.lines[node.end_lineno - 1]
        found = re.search(r"\s# (.*)$", line[len(line[:node.end_col_offset]):])
        return found.group(1) if found else ""


def prose(text):
    """Indented examples of docstrings become code blocks."""
    out, code = [], []
    for line in (text or "").split("\n"):
        if line.startswith("    "):
            code.append(line[4:])
            continue
        if code:
            out += ["", "```python", *code, "```", ""]
            code = []
        out.append(line)
    if code:
        out += ["", "```python", *code, "```", ""]
    return "\n".join(out)


def short(annotation):
    return ast.unparse(annotation).replace("'", '"') if annotation else ""


def signature(f):
    a = f.args
    parts, defaults = [], [None] * (len(a.args) - len(a.defaults)) + a.defaults
    for arg, default in zip(a.args, defaults):
        if arg.arg != "self":
            parts.append(f"{arg.arg}: {short(arg.annotation)}" + (f" = {short(default)}" if default else ""))
    if a.kwonlyargs:
        parts.append("*")
        for arg, default in zip(a.kwonlyargs, a.kw_defaults):
            parts.append(f"{arg.arg}: {short(arg.annotation)}" + (f" = {short(default)}" if default else ""))
    if a.kwarg:
        parts.append(f"**{a.kwarg.arg}: {short(a.kwarg.annotation)}")
    result = short(f.returns)
    one = f"{f.name}({', '.join(parts)})"
    if len(one) > 88:
        one = f"{f.name}(\n    " + ",\n    ".join(parts) + ")"
    return one + (f" -> {result}" if result and result != "None" else "")


def decorators(f):
    return [ast.unparse(d) for d in f.decorator_list]


def class_body(source, name, level):
    cls, out, table, operators = source.classes[name], [], [], []
    settable = {f.name for f in cls.body if isinstance(f, ast.FunctionDef) and any(d.endswith(".setter") for d in decorators(f))}
    setter_docs = {f.name: ast.get_docstring(f) for f in cls.body if isinstance(f, ast.FunctionDef) and any(d.endswith(".setter") for d in decorators(f))}
    functions = []
    body = cls.body
    for i, node in enumerate(body):
        if isinstance(node, ast.AnnAssign):
            text = source.comment(node)
            if i + 1 < len(body) and isinstance(body[i + 1], ast.Expr) and isinstance(body[i + 1].value, ast.Constant):
                text = " ".join(str(body[i + 1].value.value).split())
            table.append((node.target.id, short(node.annotation), text))
        elif isinstance(node, ast.FunctionDef):
            d = decorators(node)
            if any(x.endswith(".setter") for x in d):
                continue
            if "property" in d:
                text = " ".join(filter(None, [" ".join((ast.get_docstring(node) or "").split()), setter_docs.get(node.name) or ""]))
                table.append((node.name, short(node.returns), text + ("" if node.name in settable else " *Read only.*")))
            elif node.name in SPECIAL and name != "Settings":  # explained at the top of the class
                operators.append(f"`{SPECIAL[node.name]}`")
            elif not node.name.startswith("__"):
                functions.append(node)
    if table:
        out += [f"{'#' * level} Properties" if level == 2 else "", "", "| Name | Type | |", "|---|---|---|"]
        out += ["| `{}` | `{}` | {} |".format(n, t.replace(" | ", " or "), text.replace("|", "\\|")) for n, t, text in table]  # a | would end the cell
        out.append("")
    if functions:
        if level == 2:
            out += ["## Functions", ""]
        for f in functions:
            out += [f"{'#' * (level + 1)} {f.name} {{ #{name.lower()}-{f.name} }}", "", "```python", signature(f), "```", "", prose(ast.get_docstring(f)), ""]
    if operators:
        out += ["Works with: " + ", ".join(operators), ""]
    return out


def pages():
    source = Source()
    result = {}
    for file, (title, classes, intro) in PAGES.items():
        out = [f"# {title}", "", intro, ""]
        for n, name in enumerate(classes):
            if n or len(classes) > 1 and file == "events":
                out += [f"## {name}", ""]
            out += [prose(ast.get_docstring(source.classes[name])), ""]
            out += class_body(source, name, 2 if len(classes) == 1 or file == "game" and n == 0 else 3)
        if file == "script":
            out += ["## Functions on another computer", "", "In a multiplayer game, a line above a function of a script says where it runs: "
                    "`from oryn import Script, on_server`. See [playing together](../../guides/multiplayer.md#functions-on-another-computer). "
                    "Without a connection, they are ordinary functions. Arguments can be what messages can be, and entities; code is never sent.", ""]
            for name in ("on_server", "on_everybody", "on_owner"):
                out += [f"### @{name} {{ #{name} }}", "", prose(ast.get_docstring(source.functions[name])), ""]
        if file == "events":
            kinds = re.findall(r"'(\w+)'", source.types["EventType"])
            out += ["## Types of events", "", "For `game.on()`:", "", ", ".join(f"`{k}`" for k in kinds), ""]
        result[file] = "\n".join(out)
    out = ["---", "description: Everything that an entity can have, such as Light, RigidBody and Sound, with all values.", "---", "", "# Components", "", prose(ast.get_docstring(source.classes["Component"])), "",
           "Each entity has them by these names, or `None`. `set()` changes several values at once, and `to_dict()` returns all of them.", "",
           "```python", 'entity.light = {"color": (1, 0.5, 0), "intensity": 20}  # add or replace', "entity.light.intensity = 5                               # change",
           "entity.light = None                                      # remove", "```", ""]
    names = {short(n.annotation).split(" | ")[0]: n.target.id for n in source.classes["Entity"].body if isinstance(n, ast.AnnAssign)}
    for name, cls in source.classes.items():
        if any(ast.unparse(b) == "Component" for b in cls.bases):
            out += [f"## {name} {{ #{name.lower()} }}", "", f"`entity.{names[name]}`", "", prose(ast.get_docstring(cls)), ""] + class_body(source, name, 3)
    result["components"] = "\n".join(out)
    result["index"] = "\n".join([
        "# Reference", "", "Everything that `from oryn import ...` offers. These pages are made from `oryn.pyi`, the file that the editor also puts "
        "beside your scripts, so that code editors can complete names and point out mistakes.", "",
        "| | |", "|---|---|",
        *[f"| [{t}]({f}.md) | {i} |" for f, (t, _, i) in PAGES.items()],
        "| [Components](components.md) | The parts of an entity, such as its light, body or sound. |", "",
        "Conventions: metres, seconds, degrees; Y is up. Lights and cameras look along −Z, models along +Z. "
        "Where a `Vec3Like` is expected, a `Vec3` or three numbers such as `(0, 1, 0)` work.", ""])
    return result


def on_files(files, config):
    from mkdocs.structure.files import File
    for name, text in pages().items():
        files.append(File.generated(config, f"scripting/api/{name}.md", content=text))
    return files
