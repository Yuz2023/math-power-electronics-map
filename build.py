#!/usr/bin/env python3
"""Check data/*.json and write index.html (English) and zh.html (Chinese). Needs only Python 3.9+.

python3 build.py          check the data and rebuild both pages
python3 build.py --check  check only; also fails if a page is out of date
"""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
LAYERS = {"math", "thm", "form", "eng", "act"}
STATUS = {"open", "unnamed", "refuted", "proved", "claimed", "solved", "partial", "notmath"}
KINDS = {"same", "ideal", "tool", "analogy", "empirical"}
VERDICTS = {"works", "missing", "unused", "broken"}
DEMOS = {"sat", "margin", "pll", "switch"}
NODE_FIELDS = {"id", "layer", "label", "year", "status", "brief", "detail", "refs", "demo"}
LINK_FIELDS = {"from", "to", "kind", "verdict", "why"}


def check_node(node, errors):
    name = node.get("id", "(no id)")
    for field in ("id", "layer", "label", "brief", "detail"):
        if not isinstance(node.get(field), str) or not node[field].strip():
            errors.append(f"{name}: '{field}' is missing or empty")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", str(node.get("id", ""))):
        errors.append(f"{name}: id must use lowercase letters, digits and underscores")
    if node.get("layer") not in LAYERS:
        errors.append(f"{name}: layer must be one of {sorted(LAYERS)}")
    if node.get("layer") == "math" and "status" not in node:
        errors.append(f"{name}: a 'math' item needs a status")
    if "status" in node and node["status"] not in STATUS:
        errors.append(f"{name}: status must be one of {sorted(STATUS)}")
    if "demo" in node and node["demo"] not in DEMOS:
        errors.append(f"{name}: unknown demo '{node['demo']}'")
    for extra in set(node) - NODE_FIELDS:
        errors.append(f"{name}: unknown field '{extra}'")
    for ref in node.get("refs", []):
        if not isinstance(ref, dict) or not ref.get("text"):
            errors.append(f"{name}: each reference needs a 'text'")
        elif "url" in ref and not re.match(r"https?://[^\s\"'<>]+$", str(ref["url"])):
            errors.append(f"{name}: bad reference url '{ref['url']}'")


def check_link(link, ids, errors):
    name = f"{link.get('from')} -> {link.get('to')}"
    for end in ("from", "to"):
        if link.get(end) not in ids:
            errors.append(f"{name}: no item with id '{link.get(end)}'")
    if link.get("from") == link.get("to"):
        errors.append(f"{name}: links an item to itself")
    if link.get("kind") not in KINDS:
        errors.append(f"{name}: kind must be one of {sorted(KINDS)}")
    if link.get("verdict") not in VERDICTS:
        errors.append(f"{name}: verdict must be one of {sorted(VERDICTS)}")
    if not str(link.get("why", "")).strip():
        errors.append(f"{name}: 'why' is missing")
    for extra in set(link) - LINK_FIELDS:
        errors.append(f"{name}: unknown field '{extra}'")


def load():
    nodes, links, errors = [], [], []
    for path in sorted((ROOT / "data").glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            errors.append(f"{path.name}: not valid JSON: {err}")
            continue
        nodes += data.get("nodes", [])
        links += data.get("links", [])
    for node in nodes:
        check_node(node, errors)
    ids = collections.Counter(node.get("id") for node in nodes)
    labels = collections.Counter(node.get("label") for node in nodes)
    errors += [f"id used twice: {i}" for i, count in ids.items() if count > 1]
    errors += [f"name used twice: {i}" for i, count in labels.items() if count > 1]
    for link in links:
        check_link(link, ids, errors)
    pairs = collections.Counter((link.get("from"), link.get("to")) for link in links)
    errors += [f"link given twice: {a} -> {b}" for (a, b), count in pairs.items() if count > 1]
    linked = {end for pair in pairs for end in pair}
    errors += [f"{i}: has no link to anything" for i in ids if i not in linked]
    return nodes, links, errors


def load_chinese(nodes, links, errors):
    """Read data/zh/*.json. Anything not translated yet stays in English on the Chinese page."""
    texts, whys = {}, {}
    for path in sorted((ROOT / "data" / "zh").glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            errors.append(f"zh/{path.name}: not valid JSON: {err}")
            continue
        texts.update(data.get("nodes", {}))
        whys.update(data.get("links", {}))
    keys = {f"{link.get('from')} -> {link.get('to')}" for link in links}
    errors += [f"data/zh: no item with id '{i}'" for i in set(texts) - {n.get("id") for n in nodes}]
    errors += [f"data/zh: no link '{i}'" for i in set(whys) - keys]
    return texts, whys


def to_chinese(nodes, links, texts, whys):
    new_nodes = []
    for node in nodes:
        text = texts.get(node["id"], {})
        refs = node.get("refs", [])
        names = text.get("refs", [])
        if len(names) == len(refs):
            refs = [{**ref, "text": name} for ref, name in zip(refs, names)]
        fields = {k: text[k] for k in ("label", "brief", "detail") if text.get(k)}
        new_nodes.append({**node, **fields, "refs": refs})
    new_links = [{**ln, "why": whys.get(f"{ln['from']} -> {ln['to']}", ln["why"])} for ln in links]
    return new_nodes, new_links


def render(nodes, links, template_name):
    # The page expects references as [text, url] pairs and links under the name "edges".
    page_nodes = [
        {**node, "refs": [[ref["text"], ref.get("url", "")] for ref in node.get("refs", [])]}
        for node in nodes
    ]
    data = json.dumps({"nodes": page_nodes, "edges": links}, ensure_ascii=False).replace("</", "<\\/")
    template = (ROOT / "tools" / template_name).read_text(encoding="utf-8")
    if template.count("/*DATA*/null") != 1:
        sys.exit(f"tools/{template_name} must contain /*DATA*/null exactly once")
    return template.replace("/*DATA*/null", data)


def main():
    nodes, links, errors = load()
    texts, whys = load_chinese(nodes, links, errors)
    if errors:
        sys.exit("\n".join(errors) + f"\n\n{len(errors)} problem(s) found; the pages were not changed.")
    pages = {
        "index.html": render(nodes, links, "template.html"),
        "zh.html": render(*to_chinese(nodes, links, texts, whys), "template.zh.html"),
    }
    for name, page in pages.items():
        target = ROOT / name
        if "--check" not in sys.argv[1:]:
            target.write_text(page, encoding="utf-8")
        elif not target.exists() or target.read_text(encoding="utf-8") != page:
            sys.exit(f"{name} is out of date: run python3 build.py")
    missing = len(nodes) + len(links) - len(texts) - len(whys)
    print(f"OK: {len(nodes)} items, {len(links)} links; {missing} not yet translated into Chinese")


if __name__ == "__main__":
    main()
