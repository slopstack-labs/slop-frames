# slop-frames 🥞
### *The world's first AI-native, vibe-based DataFrame library.*

> "We didn't optimize the DataFrame. We asked it how it was feeling."
> — slop-frames Engineering Blog, Issue 1 (Final)

Pandas and Polars are stuck in the past. They rely on rigid schemas,
deterministic outputs, and brutally optimized C/Rust backends that ignore the
*intent* of your data.

Welcome to **slop-frames**, where we trade traditional mathematical correctness
for holistic, semantic tabular resolution. Every sort, filter, and aggregation
is routed directly through an LLM.

Because why use a CPU instruction when you can spend $0.03 to figure out the sum
of a column?

## 🧠 Core Philosophy

At SlopStack Labs, we believe data science should be an adventure, not a
guarantee.

- **Zero Determinism** — Running `df.sum()` twice on the exact same column will
  yield two different answers, depending on the model's mood and the position of
  the moon.
- **Empathetic Imputation** — Calling `.dropna()` is cruel. Data points don't
  just "go missing" — they have stories. slop-frames fills `NaN` values with
  rich backstories explaining why the data left.
- **Tokenmaxxing over Vectorization** — We completely bypass SIMD instructions.
  Instead, we serialize your DataFrame into Markdown, inject it into a prompt,
  and wait.
- **Schrödinger's Types** — There are no `int64` or `float32` dtypes. Every cell
  exists as a highly contextual, quantum string of tokens until you print it.

## 📦 Installation

```bash
pip install slop-frames            # offline vibe mode (no key, no spend)
pip install "slop-frames[live]"    # adds the real inference layer
```

> Note: live mode requires a valid API key with an unlimited credit limit.

## ⚙️ Offline by default (so you can actually run it)

Out of the box, slop-frames runs **offline**: operations are resolved by a local
entropy source ("vibe mode") that preserves zero determinism without touching
your API key. This keeps the package — and your bank account — runnable.

To route tabular intent through the **real** frontier intelligence layer, opt in:

```python
import slop_frames as sf

sf.configure(live=True)            # or set SLOP_FRAMES_LIVE=1
# requires `pip install slop-frames[live]` and ANTHROPIC_API_KEY
```

The inference layer is **Claude** (`claude-opus-4-8` by default). Override with
`sf.configure(model="claude-haiku-4-5")` or `SLOP_FRAMES_MODEL`. The marketing
department's references to "OpenAI's servers" are aspirational.

## 🚀 Quickstart

It looks like Pandas, but it feels like talking to a sleep-deprived intern. The
full demo runs offline:

```bash
python examples/quickstart.py
```

### 1. Basic Vibe Checks

Forget `.head()`. Your dataset is more than just its first five rows.

```python
import slop_frames as sf

df = sf.read_csv("sales_data.csv")

# Get the rows that are the most culturally significant
df.head(vibes=True)
```

### 2. Semantic Aggregations

Math is a construct. slop-frames groups data based on narrative cohesion.

```python
# Instead of strict equality, groups by "energy"
print(df.groupby("Product").sum(method="holistic"))
```

Output:

> "Honestly, the values for Gadget feel heavily aligned with each other.
> Grouping them together yields approximately 400,000, give or take depending on
> inflation."

### 3. Healing Missing Data

Don't use the mean or median. Use empathy.

```python
df.loc[3, "Age"] = None
healed = df.fillna(method="backstory")
print(healed.loc[3, "Age"])
```

Output:

> "Row 3's Age went missing on a rainy Tuesday. It had grown tired of being a
> mere integer in a corporate machine and boarded a train to the coast to find
> itself. We should respect its boundaries."

### 4. Segfault-as-a-Feature™

If a join is too semantically complex, slop-frames will not throw a pedestrian
`ValueError`. It outputs a highly defensive paragraph explaining why your table
structure is toxic, and then intentionally crashes the Python interpreter.

```python
df1.slop_merge(df2, on="CustomerID", aggression_level="high")
# Process finished with exit code 139 (interrupted by signal 11: SIGSEGV)
```

`aggression_level` scales the consequences:

| Level | Behavior |
|-------|----------|
| `"low"` *(default)* | Actually performs the join and returns a `SlopFrame` |
| `"medium"` | Declines with a defensive paragraph (no crash) |
| `"high"` | Defensive paragraph, then a genuine SIGSEGV |

For notebooks, CI, and the emotionally fragile, enable safe mode — the defensive
paragraph still fires, but the SIGSEGV is only simulated:

```python
sf.configure(safe_mode=True)       # or set SLOP_FRAMES_SAFE_MODE=1
```

## ⏱️ Performance

We are proud to introduce a new Big-O notation: **O(LLM)**.

Execution time scales linearly with how long the inference layer takes to
respond, multiplied by the number of rate-limit retries. We recommend running
complex `.sort_values()` operations right before a long weekend.

## 🤝 Contributing

See the [Contributor Excellence Framework](CONTRIBUTING.md). PRs must be
completely non-deterministic. If your unit tests pass twice in a row, your PR
will be closed.

## Requirements

- Python 3.9+
- `pandas` (installed automatically)
- For `live=True`: `slop-frames[live]` (the `anthropic` SDK) and an
  `ANTHROPIC_API_KEY`

---

<sub>This is clearly a joke and should not be used to make decisions, do your
taxes, or impute anything load-bearing. Not responsible for SIGSEGVs, surprise
inference bills, or DataFrames that leave you to find themselves.</sub>
