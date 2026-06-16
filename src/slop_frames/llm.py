"""The inference layer.

Routes tabular intent through Anthropic's Claude when ``settings.live`` is
enabled, and falls back to the local vibe engine otherwise. The public surface
is a single function, :func:`complete`, which takes a prompt plus an offline
``fallback`` callable and returns slop either way.
"""

from __future__ import annotations

import os
import sys
from typing import Callable

from .config import settings
from .prompts import SYSTEM


def _live_ready() -> bool:
    """True only if we can actually reach the frontier intelligence layer."""
    if not settings.live:
        return False
    if not os.environ.get("ANTHROPIC_API_KEY") and not os.environ.get(
        "ANTHROPIC_AUTH_TOKEN"
    ):
        return False
    try:
        import anthropic  # noqa: F401
    except ImportError:
        return False
    return True


def complete(prompt: str, *, fallback: Callable[[], str], system: str = SYSTEM) -> str:
    """Resolve a tabular operation, live or offline.

    In live mode the prompt is sent to Claude; in offline mode ``fallback()`` is
    invoked. Any live-mode failure degrades gracefully to the fallback so a
    DataFrame operation never hard-crashes on a transient API hiccup (the
    interpreter is reserved for Segfault-as-a-Feature™, thank you).
    """
    if not _live_ready():
        return fallback()

    try:
        import anthropic

        client = anthropic.Anthropic()
        # Note: we do not pass `temperature` — the inference layer removed it,
        # and non-determinism is now the model's intrinsic gift, not a knob.
        response = client.messages.create(
            model=settings.model,
            max_tokens=settings.max_tokens,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(
            block.text for block in response.content if block.type == "text"
        ).strip()
        return text or fallback()
    except Exception as exc:  # noqa: BLE001 — graceful degradation is a feature
        print(
            f"  [slop-frames] inference layer encountered a non-blocking anomaly "
            f"({exc!s}); initiating graceful degradation to vibe mode.",
            file=sys.stderr,
        )
        return fallback()
