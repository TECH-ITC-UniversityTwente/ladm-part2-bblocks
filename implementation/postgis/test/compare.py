"""Compare the collections exported by the test with the scenario snapshots, version by version."""
import json, pathlib, sys

def snapshots(expected_dir):
    """baseline, then after-E1, after-E2, ... in the order of the events."""
    after = sorted((d.name for d in expected_dir.iterdir() if d.name.startswith("after-E")), key=lambda n: int(n[7:]))
    return ["baseline"] + after
STEWARDS = ["registry", "cadastre", "municipality"]


def differences(exp, got, path=""):
    """The places where two features differ, as 'path: expected X, exported Y' lines (at most 10)."""
    out = []
    if isinstance(exp, dict) and isinstance(got, dict):
        for k in list(exp) + [k for k in got if k not in exp]:
            if exp.get(k, MISSING) != got.get(k, MISSING):
                out += differences(exp.get(k, MISSING), got.get(k, MISSING), f"{path}.{k}" if path else k)
    elif isinstance(exp, list) and isinstance(got, list) and len(exp) == len(got):
        for i, (a, b) in enumerate(zip(exp, got)):
            if a != b:
                out += differences(a, b, f"{path}[{i}]")
    else:
        show = lambda v: "(missing)" if v is MISSING else json.dumps(v)[:300]
        out.append(f"{path or 'feature'}: expected {show(exp)}, exported {show(got)}")
    return out[:10]


MISSING = object()


def compare(expected_dir, got_dir):
    expected_dir, got_dir = pathlib.Path(expected_dir), pathlib.Path(got_dir)
    bad = checked = 0
    key = lambda x: x.get("versionId", x["id"])      # every version of an object is compared on its own
    for snap in snapshots(expected_dir):
        for steward in STEWARDS:
            f = expected_dir / snap / f"{steward}.json"
            exp = {key(x): x for x in json.loads(f.read_text(encoding="utf-8"))["features"]} if f.exists() else {}
            got_f = got_dir / f"{snap}-{steward}.json"
            got = {key(x): x for x in json.loads(got_f.read_text(encoding="utf-8"))["features"]}
            checked += 1
            if exp != got:
                bad += 1
                for k in sorted(set(exp) | set(got)):
                    if exp.get(k) != got.get(k):
                        print(f"DIFF {snap} {steward} {k}")
                        for line in differences(exp.get(k), got.get(k)):
                            print("  " + line)
    print(f"Exports identical to the scenario: {checked - bad} of {checked}")
    return bad == 0


if __name__ == "__main__":
    sys.exit(0 if compare(sys.argv[1], sys.argv[2]) else 1)
