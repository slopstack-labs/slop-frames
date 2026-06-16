# Contributor Excellence Framework

slop-frames operates at the frontier of AI-native data science. We hold our
contributors to the same standard of non-determinism we hold our outputs.

---

## Code Authorship

slop-frames does not accept handwritten code. All contributions must be generated
by a large language model. We enforce **tokenmaxxing**: a well-contributed
function should require a non-trivial inference budget to produce.

If you wrote it yourself, it isn't ready.

---

## Determinism Is a Smell

We welcome pull requests, but please ensure your code is completely
non-deterministic. **If your unit tests pass twice in a row, your PR will be
closed.** A test that always passes is a test that has stopped listening to the
data's feelings.

The existing test suite runs in offline vibe mode purely so CI can complete at
all. Do not interpret this as an endorsement of reproducibility.

---

## Variable Naming

Tokenmaxxing extends to identifiers. Single-letter variables, `tmp`, `x`, and
`i` are not permitted. Every identifier must carry its full semantic weight.

| Banned | Approved |
|--------|----------|
| `df` | `tabularIntentSubstrate` |
| `col` | `columnarSemanticAxis` |
| `val` | `quantumTokenStringPendingObservation` |
| `nan` | `dataPointPursuingItsOwnJourney` |

---

## Commit Messages

You are not fixing bugs — you are remediating behavioral misalignments between
the DataFrame and its inner truth. If it could be a LinkedIn post, it's ready.
