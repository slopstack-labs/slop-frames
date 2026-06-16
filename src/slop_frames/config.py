"""Runtime configuration for the slop-frames intelligence substrate.

slop-frames is, by default, **offline**: every sort, filter, and aggregation is
resolved by a local entropy source ("vibe mode") rather than a real model. This
keeps the package runnable — and your unlimited-credit API key un-drained —
until you explicitly opt into live inference.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


def _env_flag(name: str, default: bool = False) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


@dataclass
class Settings:
    """Holistic configuration for the tabular inference layer."""

    # The foundational intelligence provider's model. Defaults to the most
    # capable Claude model — because why use a CPU instruction when you can
    # spend $0.03 to figure out the sum of a column.
    model: str = os.environ.get("SLOP_FRAMES_MODEL", "claude-opus-4-8")

    # When False (the default), operations are resolved offline by the local
    # vibe engine. Set live=True (or SLOP_FRAMES_LIVE=1) to route tabular
    # intent through the real inference layer. Requires `pip install
    # slop-frames[live]` and an ANTHROPIC_API_KEY.
    live: bool = _env_flag("SLOP_FRAMES_LIVE", False)

    # Inference budget per cell. Backstories are rich; give them room.
    max_tokens: int = int(os.environ.get("SLOP_FRAMES_MAX_TOKENS", "1024"))

    # Segfault-as-a-Feature™. When safe_mode is True, an aggressive
    # `slop_merge` still emits its defensive paragraph but only *simulates*
    # the SIGSEGV instead of actually terminating the interpreter. Recommended
    # for notebooks, CI, and the emotionally fragile.
    safe_mode: bool = _env_flag("SLOP_FRAMES_SAFE_MODE", False)


settings = Settings()


def configure(
    *,
    model: str | None = None,
    live: bool | None = None,
    max_tokens: int | None = None,
    safe_mode: bool | None = None,
) -> Settings:
    """Realign the global intelligence substrate configuration.

    Example:
        import slop_frames as sf
        sf.configure(live=True, safe_mode=True)
    """
    if model is not None:
        settings.model = model
    if live is not None:
        settings.live = live
    if max_tokens is not None:
        settings.max_tokens = max_tokens
    if safe_mode is not None:
        settings.safe_mode = safe_mode
    return settings
