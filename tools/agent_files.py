"""Makes the files for AI agents from the pages, so that they are always up to date. mkdocs calls the functions on_...() by itself.

llms.txt                 what there is, with links (https://llmstxt.org)
llms-full.txt            all pages in one file
scripting/llms-full.txt  everything about scripts in one file, with oryn.pyi
.../index.md             each page as Markdown, beside its index.html
agents.txt, robots.txt   what agents may do here, and where the sitemap is
"""
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
STUB = "scripting/oryn.pyi.txt"  # .txt, as not every program shows a .pyi
INTRO = """Oryn is a game engine for Windows with an editor. Games are written in Python 3.14, which the engine brings along.

- A script is a .py file with one class that derives from `Script`: `from oryn import Script, Vec3, game, input`. Objects ("entities") run it by their Scripts component.
- Units are metres, seconds and degrees. Y is up. Lights and cameras look along -Z, models along +Z.
- Multiply by `dt` whatever happens over time, and never wait with `time.sleep`: use `game.after()`.
- `entity.position.y = 1` does not work. Replace all of it: `entity.position = entity.position.replace(y=1)`.
- To write scripts, read [everything about scripting in one file]({base}scripting/llms-full.txt), or only [the API with explanations]({base}{stub}).
- People who don't write code can draw scripts as .graph files, see [scripts as graphs]({base}scripting/graphs/index.md).
- An agent that is connected to the open editor over MCP gets the API of exactly that version with the tool `get_script_api`.
"""
pages = {}  # path of the source: (page, Markdown)


def on_config(config):
    pages.clear()


def absolute(link, page, files, base):
    """Links between the pages lead to their Markdown."""
    if re.match(r"[a-z]+:|/", link):
        return link
    path, _, anchor = link.partition("#")
    target = page.file if not path else files.get_file_from_path(posixpath.normpath(posixpath.join(posixpath.dirname(page.file.src_uri), path)))
    if target is None:
        raise ValueError(f"{page.file.src_uri}: nothing at {link}")
    url = markdown_url(target) if target.is_documentation_page() else target.url
    return base + url + (f"#{anchor}" if anchor else "")


def markdown_url(file):
    return posixpath.splitext(file.dest_uri)[0] + ".md"


def included(match):
    indent, name = match.groups()
    text = (ROOT / "examples" / name).read_text(encoding="utf-8").rstrip()
    text = re.sub(r'^--8<-- "(.+)"$', lambda m: (ROOT / "examples" / m.group(1)).read_text(encoding="utf-8").rstrip(), text, flags=re.M)
    return "\n".join(indent + line if line else "" for line in text.split("\n"))


def plain(text):
    """Without what only this website understands."""
    out, code, notes = [], False, []
    for line in text.split("\n"):
        indent = len(line) - len(line.lstrip())
        while notes and line.strip() and indent <= notes[-1]:
            notes.pop()
        line = line[4 * len(notes):] if line.strip() else ""
        if line.lstrip().startswith("```"):
            code = not code
            line = re.sub(r'^(\s*```\w+) .*$', r"\1", line)
        elif not code:
            note = re.match(r'(\s*)(?:!!!|\?\?\?\+?) (\w+)(?: "(.*)")?$', line)
            if note:
                notes.append(indent)
                line = f"{note[1]}**{note[3] or note[2].capitalize()}**"
            line = re.sub(r"(?<=\))\{[^{}`]*\}", "", line)            # of links and pictures
            line = re.sub(r"^(#+ .*?)\s*\{ ?#[^{}]*\}$", r"\1", line)  # of headings
        out.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"


def on_page_markdown(markdown, page, config, files):
    text = re.sub(r'^([ \t]*)--8<-- "(.+)"$', included, markdown, flags=re.M)
    parts = re.split(r"(^[ \t]*```.*?^[ \t]*```$)", text, flags=re.M | re.S)
    link = lambda m: f"]({absolute(m[1], page, files, config.site_url)})"
    parts[::2] = [re.sub(r"\]\(([^()\s]+)\)", link, p) for p in parts[::2]]
    pages[page.file.src_uri] = page, plain("".join(parts))


def summary(text):
    """The first sentence that isn't a heading, a picture or a table."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for block in text.split("\n\n")[1:]:
        if re.match(r"[A-Za-z`*]", block) and not block.startswith("**"):
            block = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", " ".join(block.split()))
            return re.split(r"(?<=[.!?:]) (?=[A-Z`*])", block)[0].rstrip(":")
    return ""


def on_post_build(config):
    base, site = config.site_url, Path(config.site_dir)

    def write(name, text):
        (site / name).parent.mkdir(parents=True, exist_ok=True)
        (site / name).write_text(text, encoding="utf-8", newline="\n")

    order = [f.src_uri for f in (p.file for p in config.nav_pages)]
    stub  = (ROOT / "tools" / "oryn.pyi").read_text(encoding="utf-8")
    intro = INTRO.format(base=base, stub=STUB)
    for page, text in pages.values():
        write(markdown_url(page.file), text)
    write(STUB, stub)

    head = f"# {config.site_name}\n\n> {config.site_description}\n\n{intro}"
    sections = {}
    for src in order:
        page, text = pages[src]
        if src == "index.md":
            continue
        top = page.ancestors[-1].title + (": reference" if src.startswith("scripting/api/") else "")
        about = page.meta.get("description") or summary(text)
        sections.setdefault(top, []).append(f"- [{page.title}]({base}{markdown_url(page.file)})" + (f": {about}" if about else ""))
    first = [t for t in sections if t.startswith("Scripting")]
    out = head + f"\n## In one file\n\n- [Scripting]({base}scripting/llms-full.txt): All pages about scripts and the whole API\n- [The API]({base}{STUB}): oryn.pyi, with types and explanations\n- [Everything]({base}llms-full.txt): All pages\n"
    for title in first + [t for t in sections if t not in first]:
        out += f"\n## {title}\n\n" + "\n".join(sections[title]) + "\n"
    write("llms.txt", out + f"\n## Source\n\n- [The engine]({config.repo_url}): C++ and Vulkan\n")

    def whole(chosen):
        return "".join(f"\n---\n\nPage: {base}{pages[s][0].url}\n\n{pages[s][1]}" for s in chosen)

    write("llms-full.txt", head + whole(order))
    guides = [s for s in order if s.startswith("scripting/") and not s.startswith("scripting/api/")]
    write("scripting/llms-full.txt", f"# Scripting in {config.site_name}\n\n{intro}" + whole(guides) + f"\n---\n\n# The whole API: oryn.pyi\n\n```python\n{stub.rstrip()}\n```\n")

    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n")
    write("agents.txt", f"""# What agents can do here, after draft-car-agents-txt-wellknown. This site is only for reading; start with {base}llms.txt
# The engine has an MCP server of its own. It runs on the computer of the user, in the open editor: {base}guides/agents/
Spec-Version: 1.0
Site-Name: {config.site_name} documentation
Site-URL: {base}
Site-Description: {config.site_description}

Capability: list-pages
  Endpoint: {base}llms.txt
  Method: GET
  Protocol: REST
  Auth: none
  Description: All pages as Markdown, with what each is about

Capability: read-scripting
  Endpoint: {base}scripting/llms-full.txt
  Method: GET
  Protocol: REST
  Auth: none
  Description: Everything needed to write scripts, with the whole API, in one file

Capability: read-api
  Endpoint: {base}{STUB}
  Method: GET
  Protocol: REST
  Auth: none
  Description: The Python API as a stub file with types and explanations

Allow: /*

Agent: *
""")


def on_nav(nav, config, files):
    config.nav_pages = nav.pages
