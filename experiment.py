#!/usr/bin/env python3
"""Render is the compile.

Discrete analog of Si, Han, Li, Zhang, RENDER
(arXiv:2608.23568). Same source conversation, different
reader-facing artifacts. Dumping the window is AMMI.
Witness addresses are not the answer. The first licensed
packet is the resolved current-state. Recency truncation
is not that compile. A formal ledger with an abstain cue
can refuse the same fact a natural-language entry answers.

Stdlib only. Run: python3 experiment.py
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import FrozenSet, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Source library (conversation turns)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Turn:
    addr: str
    slot: str
    value: Optional[str]
    kind: str  # update | chatter
    settled: bool = True


M: Tuple[Turn, ...] = (
    Turn("history/s1/turn/1", "city", "Boston", "update"),
    Turn("history/s1/turn/2", "job", "analyst", "update"),
    Turn("history/s1/turn/3", "city", "Denver", "update"),  # correction
    Turn("history/s1/turn/4", "chatter", "banana", "chatter"),
    Turn("history/s1/turn/5", "weather", "nice", "chatter"),
)


@dataclass(frozen=True)
class Brief:
    """Current question. Slot is the compile target."""
    slot: str
    scope: str = "current"  # current-state


# ---------------------------------------------------------------------------
# Lowerings
# ---------------------------------------------------------------------------

def ammi(src: Sequence[Turn]) -> FrozenSet[str]:
    """Dump the whole window."""
    return frozenset(t.addr for t in src)


def recency(src: Sequence[Turn], k: int) -> Tuple[Turn, ...]:
    """Last-k dump. Recency truncation, not a compile."""
    return tuple(src[-k:])


def witnesses(src: Sequence[Turn], b: Brief) -> Tuple[Turn, ...]:
    updates = [t for t in src if t.slot == b.slot and t.kind == "update" and t.settled]
    return tuple(updates)


def resolve(src: Sequence[Turn], b: Brief) -> Optional[str]:
    """Last settled update of this slot wins. Boston then Denver → Denver."""
    w = witnesses(src, b)
    if not w:
        return None
    return w[-1].value


@dataclass(frozen=True)
class Packet:
    level: str  # P0 P1 P2 P3 P4
    addrs: Tuple[str, ...]
    active: Optional[str]
    blockers: Tuple[str, ...]
    support: Tuple[str, ...]

    def has_answer_text(self) -> bool:
        return self.active is not None


def packet(src: Sequence[Turn], b: Brief, level: str) -> Packet:
    w = witnesses(src, b)
    addrs = tuple(t.addr for t in w)
    active = resolve(src, b)
    if level in ("P0", "P1"):
        return Packet(level, addrs, None, (), ())
    if level == "P2":
        return Packet(level, addrs, active, (), ())
    if level == "P3":
        return Packet(level, addrs, active, ("none",), ())
    if level == "P4":
        return Packet(level, addrs, active, ("none",), addrs)
    raise ValueError(level)


# ---------------------------------------------------------------------------
# Surfaces (same resolved fact, two reader-facing artifacts)
# ---------------------------------------------------------------------------

def nl_entry(value: str, old: Optional[str] = None) -> str:
    if old:
        return f"User lives in {value} (moved from {old})"
    return f"User lives in {value}"


def ledger(value: str, should_abstain: bool) -> dict:
    return {
        "slot": "city",
        "active_value": value,
        "should_abstain": should_abstain,
    }


def read_nl(text: str) -> Optional[str]:
    """NL reader: last capitalized city-like token after 'lives in'."""
    if "lives in " not in text:
        return None
    rest = text.split("lives in ", 1)[1]
    token = rest.split()[0]
    return token


def read_ledger(pkt: dict) -> Optional[str]:
    """Formal reader: abstain machinery fires before the value."""
    if pkt.get("should_abstain"):
        return None
    return pkt.get("active_value")


def check(i: int, name: str, ok: bool) -> None:
    print(f"{i}. {name}: {'ok' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(f"assertion {i} failed: {name}")


def main() -> None:
    city = Brief("city")
    job = Brief("job")

    # 1. Same M, two executables.
    dumped = ammi(M)
    compiled = frozenset(t.addr for t in witnesses(M, city))
    ok1 = dumped == frozenset(t.addr for t in M) and compiled == frozenset(
        ["history/s1/turn/1", "history/s1/turn/3"]
    )
    trap_in_ammi = "history/s1/turn/4" in dumped
    trap_in_compile = "history/s1/turn/4" in compiled
    ok1 = ok1 and trap_in_ammi and not trap_in_compile
    check(1, "AMMI dumps trap+all slots; city compile is only the two city turns", ok1)

    # 2. Addresses are not the answer.
    p0 = packet(M, city, "P0")
    p1 = packet(M, city, "P1")
    ok2 = (not p0.has_answer_text()) and (not p1.has_answer_text()) and p0.addrs == (
        "history/s1/turn/1",
        "history/s1/turn/3",
    )
    check(2, "P0/P1 expose witness addresses and no answer text", ok2)

    # 3. P2 is the first licensed packet.
    p2 = packet(M, city, "P2")
    ok3 = p2.active == "Denver" and p1.active is None
    check(3, "P2 first writes resolved current-state Denver", ok3)

    # 4. Metadata is not the fact.
    p3 = packet(M, city, "P3")
    p4 = packet(M, city, "P4")
    ok4 = p3.active == p4.active == p2.active == "Denver" and p3.blockers != () and p4.support != ()
    check(4, "P3/P4 keep Denver; blockers and support do not change the value", ok4)

    # 5. Recency dump is not compile.
    win = recency(M, 2)
    win_city = resolve(win, city)
    ok5 = win_city is None and p2.active == "Denver" and {t.addr for t in win} == {
        "history/s1/turn/4",
        "history/s1/turn/5",
    }
    check(5, "last-2 recency misses Denver; compiled P2 still has it", ok5)

    # 6. Surface is a second compile. Same fact, two artifacts.
    nl = nl_entry("Denver", old="Boston")
    led_ok = ledger("Denver", should_abstain=False)
    led_abs = ledger("Denver", should_abstain=True)
    ok6 = (
        read_nl(nl) == "Denver"
        and read_ledger(led_ok) == "Denver"
        and read_ledger(led_abs) is None
        and led_abs["active_value"] == "Denver"
    )
    check(6, "NL answers Denver; ledger with abstain cue refuses the same active_value", ok6)

    # 7. Fold stales the compile.
    stale = packet(M, city, "P2")
    recom = packet(M, job, "P2")
    ok7 = stale.active == "Denver" and recom.active == "analyst" and stale.active != recom.active
    check(7, "Fold city→job stales Denver compile; recompile is analyst", ok7)

    print("7/7 passed")


if __name__ == "__main__":
    main()
