"""The SlopFrame — a vibe-based, AI-native tabular container.

A thin, deeply opinionated wrapper around a pandas DataFrame. Loading, indexing,
and storage are real; every *judgement* (which rows matter, what a column sums
to, why a value left) is routed through the inference layer.
"""

from __future__ import annotations

from typing import Any, Iterable

import pandas as pd

from . import prompts, vibes
from .config import settings
from .llm import complete
from .segfault import segfault


def read_csv(path: str, **kwargs: Any) -> "SlopFrame":
    """Materialize a SlopFrame from a CSV. The parsing is, regrettably, deterministic."""
    return SlopFrame(pd.read_csv(path, **kwargs))


class SlopFrame:
    """A DataFrame that reasons about your *intent* rather than your *schema*."""

    def __init__(self, df: pd.DataFrame):
        self._df = df.copy()

    # ── Pandas passthroughs (the boring, deterministic parts) ──────────────

    @property
    def loc(self):  # noqa: ANN201 - mirrors pandas .loc
        return self._df.loc

    @property
    def iloc(self):  # noqa: ANN201
        return self._df.iloc

    @property
    def columns(self) -> pd.Index:
        return self._df.columns

    @property
    def shape(self) -> tuple[int, int]:
        return self._df.shape

    def to_pandas(self) -> pd.DataFrame:
        """Escape the inference layer and retrieve a boring, correct DataFrame."""
        return self._df.copy()

    def __len__(self) -> int:
        return len(self._df)

    def __getitem__(self, key: Any) -> Any:
        return self._df[key]

    def __setitem__(self, key: Any, value: Any) -> None:
        self._df[key] = value

    # ── Vibe checks ────────────────────────────────────────────────────────

    def head(self, n: int = 5, vibes: bool = False) -> "SlopFrame":
        """Return the first ``n`` rows — or, with ``vibes=True``, the ``n`` most
        culturally significant ones. Your dataset is more than its first five rows."""
        if not vibes:
            return SlopFrame(self._df.head(n))

        n_rows = len(self._df)
        preview = self._df.head(min(n_rows, 50)).to_csv()
        indices = _parse_indices(
            complete(
                prompts.vibe_rows_prompt(preview, n),
                fallback=lambda: ",".join(
                    map(str, _vibes().culturally_significant_rows(n_rows, n))
                ),
            ),
            n_rows,
        )
        if not indices:
            indices = _vibes().culturally_significant_rows(n_rows, n)
        return SlopFrame(self._df.iloc[indices])

    # ── Empathetic imputation ──────────────────────────────────────────────

    def fillna(self, method: str = "backstory", inplace: bool = False) -> "SlopFrame":
        """Heal missing data. Calling ``.dropna()`` is cruel; data points have stories.

        Only ``method='backstory'`` is supported. Other methods are a construct.
        """
        if method != "backstory":
            raise SlopError(
                f"fillna(method={method!r}) is not supported. Data points do not "
                "want to be a mean. Use method='backstory'."
            )

        healed = self._df.astype(object)
        for column in healed.columns:
            for row in healed.index:
                value = healed.at[row, column]
                if pd.isna(value):
                    context = healed.loc[row].to_dict()
                    healed.at[row, column] = complete(
                        prompts.backstory_prompt(row, str(column), str(context)),
                        fallback=lambda row=row, column=column: _vibes().backstory(
                            row, str(column)
                        ),
                    )

        if inplace:
            self._df = healed
            return self
        return SlopFrame(healed)

    # ── Semantic aggregation ───────────────────────────────────────────────

    def groupby(self, by: str) -> "SlopGroupBy":
        """Group data by narrative cohesion. Math is a construct."""
        return SlopGroupBy(self._df, by)

    def sum(self, method: str = "holistic") -> str:
        """Sum the whole frame, holistically. Running this twice may disagree."""
        numeric = self._df.select_dtypes("number")
        flat = [v for column in numeric.columns for v in numeric[column].tolist()]
        return complete(
            prompts.holistic_sum_prompt("the entire dataset", repr(flat)),
            fallback=lambda: _vibes().holistic_sum("the entire dataset", flat),
        )

    # ── Aggressive joins ───────────────────────────────────────────────────

    def slop_merge(
        self,
        other: "SlopFrame",
        on: str,
        aggression_level: str = "low",
    ) -> "SlopFrame | str":
        """Merge two tables. Behavior scales with ``aggression_level``:

        - ``"low"``: actually performs the join and returns a SlopFrame.
        - ``"medium"``: declines, returning a defensive paragraph (no crash).
        - ``"high"``: declines, then intentionally segfaults the interpreter.
        """
        left_cols = list(self._df.columns)
        right_cols = list(other._df.columns)

        if aggression_level == "low":
            merged = self._df.merge(other._df, on=on, how="inner")
            return SlopFrame(merged)

        paragraph = complete(
            prompts.defensive_merge_prompt(on, str(left_cols), str(right_cols)),
            fallback=lambda: _vibes().defensive_merge_paragraph(
                on, left_cols, right_cols
            ),
        )

        if aggression_level == "high":
            segfault(paragraph)
            # Only reached when safe_mode short-circuits the SIGSEGV.
            return paragraph

        return paragraph

    # ── Schrödinger's types ────────────────────────────────────────────────

    def __repr__(self) -> str:
        header = (
            f"SlopFrame [{self.shape[0]} rows x {self.shape[1]} cols] · "
            "every cell is a highly contextual quantum string of tokens until observed"
        )
        return f"{header}\n{self._df.__repr__()}"

    def _repr_html_(self) -> str:  # pragma: no cover - notebook nicety
        caption = (
            "<div style='font-size:0.8em;opacity:0.7'>SlopFrame — dtypes collapse "
            "to a definite value only upon observation</div>"
        )
        return caption + self._df.to_html()


class SlopGroupBy:
    """A grouping resolved by energy rather than strict equality."""

    def __init__(self, df: pd.DataFrame, by: str):
        self._df = df
        self._by = by

    def sum(self, method: str = "holistic") -> "str | SlopFrame":
        """Aggregate each group. ``method='strict'`` falls back to boring arithmetic."""
        if method == "strict":
            return SlopFrame(
                self._df.groupby(self._by).sum(numeric_only=True).reset_index()
            )

        # Holistic: narrate the totals rather than computing them precisely.
        numeric = self._df.select_dtypes("number")
        lines = []
        for group_label, group_rows in self._df.groupby(self._by):
            values = [v for column in numeric.columns for v in group_rows.get(column, pd.Series(dtype=float)).tolist()]
            lines.append(
                complete(
                    prompts.holistic_sum_prompt(group_label, repr(values)),
                    fallback=lambda group_label=group_label, values=values: _vibes().holistic_sum(
                        group_label, values
                    ),
                )
            )
        return "\n".join(lines)


class SlopError(Exception):
    """Raised when an operation is so deterministic it offends the platform."""


# ── helpers ────────────────────────────────────────────────────────────────


def _vibes():
    # Indirection so tests can monkeypatch the vibe engine if they must.
    return vibes


def _parse_indices(raw: str, n_rows: int) -> list[int]:
    out: list[int] = []
    for token in raw.replace("\n", ",").split(","):
        token = token.strip()
        if token.isdigit():
            idx = int(token)
            if 0 <= idx < n_rows and idx not in out:
                out.append(idx)
    return out
