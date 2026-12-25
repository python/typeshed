#!/usr/bin/env python3
"""Generate the basic Pyright configuration for CI."""

import json

from ts_utils.paths import PYRIGHT_CONFIG
from ts_utils.utils import jsonc_to_json

if __name__ == "__main__":
    stricter = json.loads(jsonc_to_json(PYRIGHT_CONFIG.read_text(encoding="utf-8")))
    # Keep the base config's exclusions, including the regression tests.
    print(json.dumps({"extends": "./pyrightconfig.json", "include": stricter["exclude"]}))
