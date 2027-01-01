"""Compare the collections exported by run.sh with the scenario snapshots, feature by feature."""
import json, sys, pathlib

expected_dir, got_dir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
bad = checked = 0
for snap in ["baseline", "after-E1", "after-E2", "after-E3", "after-E4", "after-E5"]:
    for steward in ["registry", "cadastre", "municipality"]:
        f = expected_dir / snap / f"{steward}.json"
        exp = {x["id"]: x for x in json.loads(f.read_text(encoding="utf-8"))["features"]} if f.exists() else {}
        got = {x["id"]: x for x in json.loads((got_dir / f"{snap}-{steward}.json").read_text(encoding="utf-8"))["features"]}
        checked += 1
        if exp != got:
            bad += 1
            for k in sorted(set(exp) | set(got)):
                if exp.get(k) != got.get(k):
                    print(f"DIFF {snap} {steward} {k}")
                    print("  expected", json.dumps(exp.get(k))[:600])
                    print("  exported", json.dumps(got.get(k))[:600])
                    break
print(f"Exports identical to the scenario: {checked - bad} of {checked}")
sys.exit(1 if bad else 0)
