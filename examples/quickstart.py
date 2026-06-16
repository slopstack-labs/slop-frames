"""slop-frames quickstart.

Runs entirely offline (vibe mode) — no API key required, no money spent. It
*looks* like Pandas, but it *feels* like talking to a sleep-deprived intern.

    python examples/quickstart.py
"""

import os

import slop_frames as sf

# Keep the interpreter alive for the demo. Remove this (and set
# aggression_level="high") to experience Segfault-as-a-Feature in full.
sf.configure(safe_mode=True)

HERE = os.path.dirname(__file__)
df = sf.read_csv(os.path.join(HERE, "sales_data.csv"))

print("=" * 70)
print("1. Basic vibe check — the most culturally significant rows")
print("=" * 70)
print(df.head(vibes=True))

print("\n" + "=" * 70)
print("2. Semantic aggregation — groupby resolved by energy")
print("=" * 70)
print(df.groupby("Product").sum(method="holistic"))

print("\n" + "=" * 70)
print("3. Healing missing data with empathy")
print("=" * 70)
healed = df.fillna(method="backstory")
print(f"Row 2's Age is now:\n  {healed.loc[2, 'Age']}")

print("\n" + "=" * 70)
print("4. Segfault-as-a-Feature (simulated under safe_mode)")
print("=" * 70)
other = sf.read_csv(os.path.join(HERE, "sales_data.csv"))
df.slop_merge(other, on="CustomerID", aggression_level="high")

print("\nThe interpreter survived. You were lucky this time.")
