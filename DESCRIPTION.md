# Render is the compile

The reader-facing artifact is a compile, not a dump of the
source conversation. Witness addresses are not the answer.
The first licensed packet writes the resolved current-state.
Recency truncation is not that compile. A formal ledger with
an abstain cue can refuse the same fact a natural-language
entry answers.

**Falsifier:** AMMI and the city compile emit the same addrs;
the chatter trap appears in the city compile; P0/P1 already
carry Denver; P2 is not Denver, or P1 already has an active
value; P3/P4 change the resolved value; last-2 recency still
resolves Denver; NL fails to read Denver, or a ledger with
should_abstain still answers; Fold city→job leaves the
compile on Denver.

## Source

Si, Han, Li, Zhang. *RENDER: Controlling Reader-Facing
Evidence in LLM Memory Evaluation.* arXiv:2608.23568,
26 August 2026. https://arxiv.org/abs/2608.23568

This is not LongMemEval, not 238k API calls, and not the
42.4–72.6 point figure. Those are the paper's measurements.
This pack is the discrete contract: dump ≠ compile, address ≠
answer, recency ≠ resolve, surface ≠ source.

Public neighbor: [compile-dont-inject](https://github.com/StarDust-zz/compile-dont-inject).

## Object

```
M        = conversation turns (source library)
b_t      = Brief State = current slot (city or job)
AMMI     = dump every addr in M
recency  = last-k turns
witness  = settled updates of b_t.slot
resolve  = last witness value (Boston then Denver → Denver)
P0/P1    = witness addrs, no active
P2       = first packet that writes active = resolve(M, b_t)
P3/P4    = P2 plus blockers / support
NL       = "User lives in Denver (moved from Boston)"
ledger   = {active_value, should_abstain}
```

P2 is one compile (Brief State licenses the resolved value).
The surface is a second compile (NL vs ledger). Neither
writes new source. Fold the slot and the old packet is stale.

Library is five turns: Boston, analyst, Denver (correction),
banana chatter, weather. Current-city compile is the two city
turns. Recency k=2 is chatter+weather.

## What ran (7/7)

1. **Same M, two executables.** AMMI dumps the trap and every
   slot. City compile is only the two city addrs.
2. **Addresses are not the answer.** P0/P1 have the two addrs
   and no active text.
3. **P2 is the first licensed packet.** P2.active = Denver.
   P1.active is empty.
4. **Metadata is not the fact.** P3/P4 keep Denver. Blockers
   and support do not change the value.
5. **Recency dump is not compile.** Last-2 misses Denver.
   Compiled P2 still has it.
6. **Surface is a second compile.** NL answers Denver. A
   ledger with should_abstain refuses the same active_value.
7. **Fold stales the compile.** city→job: stale Denver,
   recompile analyst.

## Keepers

If 7/7 pass, the object that is now a fact is: **the
reader-facing artifact is a compile.** Dumping M is AMMI.
Witness addresses are not a license. Recency truncation is a
different lowering. An abstain cue is a second compile against
the same fact, not a missing value.

Nothing here is LongMemEval, LoCoMo, HotpotQA, or a live
reader. Those stay the paper's.
