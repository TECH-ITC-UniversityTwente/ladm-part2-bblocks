"""Compare the collections exported by the test with the scenario snapshots, feature by feature."""
import json, pathlib, sys

SNAPSHOTS = ["baseline", "after-E1", "after-E2", "after-E3", "after-E4", "after-E5"]
STEWARDS = ["registry", "cadastre", "municipality"]


def compare(expected_dir, got_dir):
    expected_dir, got_dir = pathlib.Path(expected_dir), pathlib.Path(got_dir)
    bad = checked = 0
    for snap in SNAPSHOTS:
        for steward in STEWARDS:
            f = expected_dir / snap / f"{steward}.json"
            exp = {x["id"]: x for x in json.loads(f.read_text(encoding="utf-8"))["features"]} if f.exists() else {}
            got_f = got_dir / f"{snap}-{steward}.json"
            got = {x["id"]: x for x in json.loads(got_f.read_text(encoding="utf-8"))["features"]}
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
    return bad == 0


if __name__ == "__main__":
    sys.exit(0 if compare(sys.argv[1], sys.argv[2]) else 1)
