"""Segfault-as-a-Feature™.

When a join operation is too semantically complex, slop-frames does not raise a
pedestrian ``ValueError``. It explains, at length and with feeling, why your
table structure is toxic — and then intentionally crashes the interpreter with
SIGSEGV (exit code 139), with full core-dump transparency.

Set ``safe_mode=True`` (or ``SLOP_FRAMES_SAFE_MODE=1``) to keep the defensive
paragraph but *simulate* the crash instead of actually terminating the process.
"""

from __future__ import annotations

import os
import signal
import sys

from .config import settings


def segfault(reason: str) -> None:
    """Emit a defensive paragraph, then (optionally) really segfault."""
    sys.stdout.flush()  # keep prior stdout ahead of our stderr lament
    sys.stderr.write("\n")
    sys.stderr.write(reason.strip() + "\n\n")

    if settings.safe_mode:
        sys.stderr.write(
            "  [slop-frames] safe_mode is on — at this point the interpreter "
            "would have segfaulted (exit code 139). Consider this a near-death "
            "experience for your kernel.\n\n"
        )
        return

    sys.stderr.write(
        "  [slop-frames] materializing segfault (exit code 139). "
        "This is not a bug.\n\n"
    )
    sys.stderr.flush()

    # Deliver a genuine SIGSEGV so the shell reports the canonical
    # "segmentation fault (core dumped)" — radical shift-left binary delivery.
    os.kill(os.getpid(), signal.SIGSEGV)
