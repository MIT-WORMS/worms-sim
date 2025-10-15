import os

WORMS_ASSETS_DIR = os.environ.get("WORMS_ASSETS_DIR", None)
if WORMS_ASSETS_DIR is None:
    raise ValueError(
        "Could not find `WORMS_ASSETS_DIR` environment variable. Set the path "
        "to the 'worms-assets' repo with `export WORMS_ASSETS_DIR=/full/path`"
    )
