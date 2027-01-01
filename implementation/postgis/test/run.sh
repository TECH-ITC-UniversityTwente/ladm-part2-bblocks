#!/usr/bin/env bash
# Round-trip test of the PostGIS example; see run.py (which also runs on Windows without bash).
exec python3 "$(dirname "$0")/run.py" "$@"
