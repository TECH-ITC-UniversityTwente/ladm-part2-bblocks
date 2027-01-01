"""Check a JSON file against a block of this register with JSON Schema.

Usage: python tools/check_json.py <block> <file>, e.g. profiles.tellaria.feature-collection change-set.json
"""
# pip install jsonschema referencing requests pyyaml
import json, sys, requests, yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

REGISTER = "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/"

def fetch(uri):
    r = requests.get(uri, timeout=30)
    r.raise_for_status()
    return yaml.safe_load(r.text)          # JSON is valid YAML, so this reads both

def explain(e):
    # A collection accepts each feature under one of several schemas (oneOf). Report the errors of the
    # schema whose featureType matches, not "not valid under any of the given schemas".
    if e.validator in ("oneOf", "anyOf") and e.context:
        branches = {}
        for c in e.context:
            branches.setdefault(c.schema_path[0], []).append(c)
        fit = [b for b in branches.values() if not any(list(c.path)[:1] == ["featureType"] for c in b)]
        if len(fit) == 1:
            return [x for c in fit[0] for x in explain(c)]
    return [e]

def check(block, data):
    schema = fetch(REGISTER + block.replace(".", "/") + "/schema.json")
    registry = Registry(retrieve=lambda uri: Resource.from_contents(fetch(uri)))
    return Draft202012Validator(schema, registry=registry).iter_errors(data)

if __name__ == "__main__":
    block, path = sys.argv[1], sys.argv[2]   # e.g. profiles.tellaria.feature-collection change-set.json
    errors = [x for e in check(block, json.load(open(path, encoding="utf-8"))) for x in explain(e)]
    for e in errors:
        print("/".join(map(str, e.absolute_path)) or "(root)", "-", e.message)
    print(f"{len(errors)} error(s)")
