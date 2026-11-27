import sys
import unittest
from decimal import Decimal
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT / "examples"))

from reconciliation_engine import (  # noqa: E402
    Invoice,
    Transaction,
    approve,
    money,
    propose_matches,
)


class ReconciliationEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.invoices = [
            Invoice("INV-1", "REF-001", "Demo One", Decimal("100.00")),
            Invoice("INV-2", "REF-002", "Demo Two", Decimal("75.00")),
            Invoice("INV-3", "REF-003", "Demo Two", Decimal("75.00")),
        ]

    def test_unique_reference_and_amount_is_proposed(self) -> None:
        result = propose_matches(
            self.invoices,
            [Transaction("TX-1", "ref / 001", "Demo One", Decimal("100.00"))],
            "preparer@example.test",
        )
        self.assertEqual("proposed", result[0].status)
        self.assertEqual("INV-1", result[0].invoice_id)

    def test_multiple_party_amount_candidates_are_quarantined(self) -> None:
        result = propose_matches(
            self.invoices,
            [Transaction("TX-2", "unknown", "Demo Two", Decimal("75.00"))],
            "preparer@example.test",
        )
        self.assertEqual("ambiguous", result[0].status)
        self.assertIsNone(result[0].invoice_id)

    def test_preparer_cannot_approve_own_proposal(self) -> None:
        proposal = propose_matches(
            self.invoices,
            [Transaction("TX-3", "REF-001", "Demo One", Decimal("100.00"))],
            "preparer@example.test",
        )[0]
        with self.assertRaises(PermissionError):
            approve(proposal, "PREPARER@example.test")

    def test_different_user_can_approve_deterministic_proposal(self) -> None:
        proposal = propose_matches(
            self.invoices,
            [Transaction("TX-4", "REF-001", "Demo One", Decimal("100.00"))],
            "preparer@example.test",
        )[0]
        decision = approve(proposal, "approver@example.test")
        self.assertEqual("approved", decision["status"])
        self.assertEqual(proposal.decision_id, decision["decision_id"])

    def test_decision_id_is_stable_for_replay(self) -> None:
        transaction = Transaction("TX-5", "REF-001", "Demo One", Decimal("100.00"))
        first = propose_matches(self.invoices, [transaction], "one@example.test")[0]
        second = propose_matches(self.invoices, [transaction], "one@example.test")[0]
        self.assertEqual(first.decision_id, second.decision_id)

    def test_money_rejects_non_finite_values(self) -> None:
        with self.assertRaises(ValueError):
            money("NaN")


if __name__ == "__main__":
    unittest.main()
