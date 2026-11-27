"""Clean-room reconciliation and four-eyes approval example.

The module uses synthetic inputs and only Python's standard library.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterable


MONEY_PLACES = Decimal("0.01")


def money(value: str) -> Decimal:
    """Parse and normalize a financial value to two decimal places."""
    try:
        parsed = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"invalid monetary value: {value!r}") from exc
    if not parsed.is_finite():
        raise ValueError("monetary values must be finite")
    return parsed.quantize(MONEY_PLACES)


def normalized_reference(value: str) -> str:
    """Normalize a reference without attempting fuzzy business inference."""
    return re.sub(r"[^A-Z0-9]", "", value.upper())


@dataclass(frozen=True)
class Invoice:
    invoice_id: str
    reference: str
    counterparty: str
    outstanding: Decimal


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    reference: str
    counterparty: str
    amount: Decimal


@dataclass(frozen=True)
class Proposal:
    transaction_id: str
    invoice_id: str | None
    status: str
    reason: str
    prepared_by: str
    decision_id: str


def _decision_id(transaction_id: str, invoice_id: str | None, status: str) -> str:
    payload = "|".join((transaction_id, invoice_id or "-", status))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:20]


def propose_matches(
    invoices: Iterable[Invoice],
    transactions: Iterable[Transaction],
    prepared_by: str,
) -> list[Proposal]:
    """Return deterministic proposals and quarantine every ambiguous record."""
    invoice_list = list(invoices)
    proposals: list[Proposal] = []

    for transaction in transactions:
        exact_reference = [
            invoice
            for invoice in invoice_list
            if normalized_reference(invoice.reference)
            == normalized_reference(transaction.reference)
            and invoice.outstanding == transaction.amount
        ]

        if len(exact_reference) == 1:
            invoice = exact_reference[0]
            status = "proposed"
            reason = "unique exact reference and amount"
        elif len(exact_reference) > 1:
            invoice = None
            status = "ambiguous"
            reason = "multiple invoices share the exact reference and amount"
        else:
            exact_party_amount = [
                invoice
                for invoice in invoice_list
                if invoice.counterparty.casefold() == transaction.counterparty.casefold()
                and invoice.outstanding == transaction.amount
            ]
            if len(exact_party_amount) == 1:
                invoice = exact_party_amount[0]
                status = "review_required"
                reason = "unique counterparty and amount; reference did not match"
            elif len(exact_party_amount) > 1:
                invoice = None
                status = "ambiguous"
                reason = "multiple invoices share counterparty and amount"
            else:
                invoice = None
                status = "unmatched"
                reason = "no deterministic candidate"

        invoice_id = invoice.invoice_id if invoice else None
        proposals.append(
            Proposal(
                transaction_id=transaction.transaction_id,
                invoice_id=invoice_id,
                status=status,
                reason=reason,
                prepared_by=prepared_by,
                decision_id=_decision_id(
                    transaction.transaction_id, invoice_id, status
                ),
            )
        )

    return proposals


def approve(proposal: Proposal, approved_by: str) -> dict[str, str]:
    """Approve a deterministic proposal with four-eyes separation."""
    if proposal.status != "proposed":
        raise ValueError("only deterministic proposals can be approved")
    if approved_by.casefold() == proposal.prepared_by.casefold():
        raise PermissionError("preparer and approver must be different users")
    return {
        "decision_id": proposal.decision_id,
        "transaction_id": proposal.transaction_id,
        "invoice_id": proposal.invoice_id or "",
        "prepared_by": proposal.prepared_by,
        "approved_by": approved_by,
        "status": "approved",
    }


def _load_records(payload: dict[str, Any]) -> tuple[list[Invoice], list[Transaction]]:
    invoices = [
        Invoice(
            invoice_id=item["invoice_id"],
            reference=item["reference"],
            counterparty=item["counterparty"],
            outstanding=money(item["outstanding"]),
        )
        for item in payload["invoices"]
    ]
    transactions = [
        Transaction(
            transaction_id=item["transaction_id"],
            reference=item["reference"],
            counterparty=item["counterparty"],
            amount=money(item["amount"]),
        )
        for item in payload["transactions"]
    ]
    return invoices, transactions


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="synthetic JSON input")
    parser.add_argument("--prepared-by", default="operator@example.test")
    arguments = parser.parse_args()
    payload = json.loads(arguments.input.read_text(encoding="utf-8"))
    invoices, transactions = _load_records(payload)
    proposals = propose_matches(invoices, transactions, arguments.prepared_by)
    print(
        json.dumps(
            [
                {
                    **proposal.__dict__,
                }
                for proposal in proposals
            ],
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
