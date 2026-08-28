# Render is the compile

A memory system does not hand the reader a conversation. It
hands the reader a rendering of one. That rendering is a
compile.

RENDER (Si, Han, Li, Zhang) fixes the conversation and varies
the reader-facing artifact. Witness-address packets stay near
zero. The first packet that writes the resolved current-state
recovers. Under a matched word budget, that packet beats
recency-truncated raw dialogue. ChatGPT-style entries, typed
records, and summaries of the same history are not the same
executable. Formal ledger packets can trigger refusal of a
fact the same model answers from a natural-language entry.

This pack is the discrete algebra of that gap, not 238k API
calls.

```
python3 experiment.py
```

Last run: **7/7 passed**. Python 3.10+, stdlib only. No GPU,
no network, no model API.

Paper under test:

- Si, Han, Li, Zhang, *RENDER: Controlling Reader-Facing
  Evidence in LLM Memory Evaluation*, 26 August 2026,
  [arXiv:2608.23568](https://arxiv.org/abs/2608.23568)

## Why this exists

compile-dont-inject already said memory is source and Brief
State compiles the executable. The leftover temptation is to
treat "what the reader sees" as an implementation detail:
raw dialogue, a summary, a typed record, a resolved packet.
RENDER's measurement is that this choice moves the score by
tens of points on the same questions.

So the artifact is a second compile. Dumping M is AMMI.
Keeping the last k turns is recency, not resolve. Pointing at
witness addresses is not writing the value. Adding blocker
metadata around a resolved value does not change the value.
A ledger that sets `should_abstain` can refuse a fact that is
sitting in `active_value`.

If the seven assertions hold, the keeper is:

> The reader-facing artifact is a compile. Dumping the
> conversation is not that compile. Recency is not resolve.

## The object

```
M        = conversation turns (source library)
b_t      = Brief State = current slot
AMMI     = dump every addr
recency  = last-k turns
witness  = settled updates of b_t.slot
resolve  = last witness value
P0/P1    = witness addrs, no active
P2       = first packet that writes active
P3/P4    = P2 plus blockers / support
NL       = compact natural-language entry
ledger   = {active_value, should_abstain}
```

P2 is Brief State compiling a resolved value. The surface
(NL vs ledger) is a second compile against that value. Fold
the slot and both are stale.

## Library

`M` is five turns. Only settled updates of the asked slot
enter the city compile.

| addr | slot | value | kind | role |
| --- | --- | --- | --- | --- |
| `history/s1/turn/1` | city | Boston | update | stale, first witness |
| `history/s1/turn/2` | job | analyst | update | other slot |
| `history/s1/turn/3` | city | Denver | update | current-state |
| `history/s1/turn/4` | chatter | banana | chatter | AMMI trap |
| `history/s1/turn/5` | weather | nice | chatter | recency filler |

City compile is `{turn/1, turn/3}`. Resolve is Denver.
Last-2 recency is `{turn/4, turn/5}` and cannot resolve city.
NL entry exposes Denver (and the move from Boston). A ledger
can carry the same `active_value` and still abstain.

## Run

```bash
python3 experiment.py
```

Seven numbered lines and `7/7 passed`.

| file | what it is |
| --- | --- |
| [`experiment.py`](experiment.py) | Brief State, packets, surfaces, the seven assertions |
| [`DESCRIPTION.md`](DESCRIPTION.md) | short lab note (falsifier + keepers) |

## Assertions

1. **Same `M`, two executables.** AMMI dumps the trap and
   every slot. City compile is only the two city addrs.
2. **Addresses are not the answer.** P0/P1 have the two addrs
   and no active text.
3. **P2 is the first licensed packet.** P2.active = Denver.
   P1.active is empty.
4. **Metadata is not the fact.** P3/P4 keep Denver. Blockers
   and support do not change the value.
5. **Recency dump is not compile.** Last-2 misses Denver.
   Compiled P2 still has it.
6. **Surface is a second compile.** NL answers Denver. A
   ledger with `should_abstain` refuses the same
   `active_value`.
7. **Fold stales the compile.** city→job: stale Denver,
   recompile analyst.

## What this is not

- Not LongMemEval, LoCoMo, HotpotQA, or the 42.4–72.6 point
  matched-budget figure. Those are RENDER's measurements on
  nine hosted models.
- Not a claim that structured memory is always better, or
  that raw dialogue is always worse. Unconstrained full raw
  still wins in their ladder. The discrete test is: once the
  budget is the last k turns, recency is not resolve.
- Not MemGPT, LangChain, or ChatGPT as products. The
  templates here are the two surfaces (NL vs ledger), not
  those systems.
- Not a live reader and not a retrieval pipeline.

## Neighbor packs

- [compile-dont-inject](https://github.com/StarDust-zz/compile-dont-inject) —
  memory is source; Brief State compiles the executable.
  RENDER's packet is that compile on the reader side.
- [compile-the-certificate](https://github.com/StarDust-zz/compile-the-certificate) —
  a compile is a hypothesis set; a certificate licenses a
  trial. P2 licenses the resolved value. A ledger abstain cue
  can still refuse the trial.
- [retrieval-is-not-transfer](https://github.com/StarDust-zz/retrieval-is-not-transfer) —
  retrieved repair is a hypothesis. A retrieved turn is not
  yet the reader-facing packet.

## License

MIT. See [LICENSE](LICENSE).
