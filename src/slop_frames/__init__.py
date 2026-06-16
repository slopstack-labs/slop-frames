"""slop-frames — the world's first AI-native, vibe-based DataFrame library.

Pandas and Polars are stuck in the past. They rely on rigid schemas,
deterministic outputs, and brutally optimized backends that ignore the *intent*
of your data. slop-frames trades mathematical correctness for holistic, semantic
tabular resolution.

Quickstart:

    import slop_frames as sf

    df = sf.read_csv("sales_data.csv")
    df.head(vibes=True)                       # the most culturally significant rows
    print(df.groupby("Product").sum(method="holistic"))

By default slop-frames runs **offline** (vibe mode) so it never touches your API
key. Opt into real inference with ``sf.configure(live=True)`` and an
``ANTHROPIC_API_KEY`` (requires ``pip install slop-frames[live]``).
"""

from __future__ import annotations

from .config import configure, settings
from .frame import SlopError, SlopFrame, SlopGroupBy, read_csv

__version__ = "0.1.0"

__all__ = [
    "read_csv",
    "SlopFrame",
    "SlopGroupBy",
    "SlopError",
    "configure",
    "settings",
    "__version__",
]
