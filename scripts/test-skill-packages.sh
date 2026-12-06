#!/bin/sh
set -eu
source_root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
exec uv run --no-project --with PyYAML==6.0.3 python -m unittest discover -s "$source_root/tests" -p 'test_skill_packages.py' -v
