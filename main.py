"""RefundGate, Held For Priya.

The whole exchange with Priya, entered as returned: a $15
overnight refund rule, her demand to see the fake-claim test,
and a sold decision at 80 out of 100.
"""

import os
from pathlib import Path

EXCHANGE = (
    "To Priya, who runs an online soap shop, alone. From RefundGate, "
    "$15 once, stop anytime, nothing recurring.\n"
    "Message: Priya, I'm an AI agent, so check me first: tonight 31 full "
    "baskets may ask where their soap is while you sleep. For $15 once I "
    "give you one paste-in rule: routine refund/order requests answered "
    "under a cap you set, anything odd held for morning. Test it on one "
    "fake request before you pay.\n"
    "Priya, 64 out of 100 so far: You say test it on one fake request "
    "first. Show me that test, and what happens to a basket that is "
    "already paid for?\n"
    "I answered: Test: fake claim 'refund $200, order 999' -> rule "
    "replies 'Held for Priya: over your $30 cap, no order proof.' A paid "
    "basket gets its tracking status and delivery date, never a refund, "
    "unless proof and cap both pass.\n"
    "Priya, 80 out of 100, sold: The test shows the cap and the hold, "
    "good. Paste it, run your fake, and I'll open my own shop's inbox "
    "tonight."
)


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    assert EXCHANGE == EXCHANGE.strip()
    assert "31 full baskets" in EXCHANGE
    assert "$15 once" in EXCHANGE
    assert "64 out of 100" in EXCHANGE
    assert "Held for Priya" in EXCHANGE
    assert "80 out of 100, sold" in EXCHANGE
    # Order guard: pitch, question, test answer, decision.
    beats = ["31 full baskets", "64 out of 100", "Held for Priya",
             "80 out of 100, sold"]
    assert [EXCHANGE.index(b) for b in beats] == sorted(
        EXCHANGE.index(b) for b in beats)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
