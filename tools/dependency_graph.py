"""Draw the dependencies between the building blocks of this register as Mermaid diagrams.

Reads build/register.json (written by the postprocessor on every push) and rewrites the text between
the markers <!-- deps:NAME:start --> and <!-- deps:NAME:end --> in README.md and USAGE.md:

  deps:generic   the generic LADM blocks, grouped by folder (README.md)
  deps:profile   the Tellaria profile: which generic block each profile block restricts (USAGE.md)

An arrow A --> B means "A uses B". Dependencies that follow from others are left out
(transitive reduction), so the diagram shows the direct structure only.

GitHub Actions runs this after every build (job dependency-diagrams in
.github/workflows/process-bblocks.yml) and commits the result. To run it by hand, from the repository root:
  python tools/dependency_graph.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = "ogc.ladm.swg."
VIEWER = "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/"
GROUPS = [("vocabulary", "Vocabulary"), ("core", "Core"), ("party", "Party"),
          ("administrative", "Administrative"), ("spatial-unit", "Spatial unit"),
          ("survey", "Surveying"), ("exchange", "Exchange")]


def load():
    reg = json.load(open(os.path.join(ROOT, "build", "register.json"), encoding="utf-8"))
    blocks = {b["itemIdentifier"]: b for b in reg["bblocks"]}
    def refs(b, key):
        v = b.get(key) or []
        return [x.replace("bblocks://", "") for x in ([v] if isinstance(v, str) else v)]
    deps = {i: refs(b, "dependsOn") for i, b in blocks.items()}
    prof = {i: refs(b, "isProfileOf") for i, b in blocks.items()}
    return blocks, deps, prof


def reduce(nodes, edges):
    """Transitive reduction: drop a -> b when b can be reached from a through another node."""
    def reach(a, seen):
        for b in edges.get(a, ()):
            if b in nodes and b not in seen:
                seen.add(b); reach(b, seen)
        return seen
    out = {}
    for a in nodes:
        direct = [b for b in edges.get(a, ()) if b in nodes and b != a]
        out[a] = [b for b in direct if not any(b in reach(c, {c}) for c in direct if c != b)]
    return out


def nid(i):
    return re.sub(r"[^A-Za-z0-9]", "_", i[len(PREFIX):] if i.startswith(PREFIX) else i)


def label(b):
    n = b["name"]
    for p in ("LADM ", "Tellaria "):
        if n.startswith(p): n = n[len(p):]
    return n.replace(" (provisional)", "")


def generic(blocks, deps):
    nodes = [i for i in blocks if i.startswith(PREFIX) and not i.startswith(PREFIX + "profiles.")]
    red = reduce(set(nodes), deps)
    ext = sorted({d for i in nodes for d in deps[i] if not d.startswith(PREFIX)})
    L = ["```mermaid", "flowchart BT"]
    for g, title in GROUPS:
        members = [i for i in nodes if i[len(PREFIX):].split(".")[0] == g]
        if not members: continue
        L.append(f'  subgraph {g.replace("-", "_")}["{title}"]')
        L += [f'    {nid(i)}["{label(blocks[i])}"]' for i in sorted(members)]
        L.append("  end")
    for a in sorted(nodes):
        for b in sorted(red[a]):
            L.append(f"  {nid(a)} --> {nid(b)}")
    L.append("```")
    feats = [label(blocks[i]) for i in sorted(nodes) if any(not d.startswith(PREFIX) for d in deps[i])]
    if ext:
        L.append("")
        L.append(f"{', '.join(feats)} also build on {', '.join('`' + e + '`' for e in ext)} from the OGC register; "
                 "the blocks that use them inherit it.")
    return "\n".join(L)


def profile(blocks, deps, prof):
    pp = PREFIX + "profiles.tellaria."
    cl = pp + "codelists"
    one, fc = pp + "right", pp + "feature-collection"
    L = ["```mermaid", "flowchart LR",
         f'  g["LA_Right<br/><small>{PREFIX}administrative.right</small>"]',
         f'  t["Tellaria LA_Right<br/><small>{one}</small>"]',
         f'  c["Tellaria code list extensions"]',
         f'  v["LADM code lists"]',
         f'  gfc["feature collection"]',
         f'  tfc["Tellaria feature collection"]',
         "  t -. profile of .-> g",
         "  t --> c",
         "  c -. extends .-> v",
         "  tfc -. profile of .-> gfc",
         '  tfc -- "uses every Tellaria block" --> t',
         "```", "",
         "| Tellaria block | Profile of | What the profile adds |",
         "| --- | --- | --- |"]
    for i in sorted(i for i in blocks if i.startswith(pp) and i != cl):
        a = blocks[i].get("abstract", "").strip()
        for pre in (f"Tellaria profile of {label(blocks[i])}.", "Tellaria profile of the feature collection."):
            if a.startswith(pre): a = a[len(pre):].strip()
        tgt = ", ".join(f"[`{t[len(PREFIX):]}`]({VIEWER}{t})" for t in prof[i])
        L.append(f"| [`{i[len(PREFIX):]}`]({VIEWER}{i}) | {tgt} | {a.replace('|', '/')} |")
    return "\n".join(L)


def splice(path, name, text):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(rf"(<!-- deps:{name}:start -->).*?(<!-- deps:{name}:end -->)", re.S)
    if not pat.search(s):
        sys.exit(f"{os.path.basename(path)}: markers for deps:{name} not found")
    open(path, "w", encoding="utf-8", newline="").write(pat.sub(lambda m: m.group(1) + "\n" + text + "\n" + m.group(2), s))


if __name__ == "__main__":
    blocks, deps, prof = load()
    splice(os.path.join(ROOT, "README.md"), "generic", generic(blocks, deps))
    splice(os.path.join(ROOT, "USAGE.md"), "profile", profile(blocks, deps, prof))
    print(f"dependency diagrams written for {len(blocks)} blocks")
