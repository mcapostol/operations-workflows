# Enterprise Operations Workflow Engineering

Selected, anonymized engineering case studies by **Cristian Marius Apostol**.

I design and deliver operational software where authorization, traceability,
reconciliation, and recovery matter as much as the user interface. The systems
represented here cover professional-services operations, regulated approvals,
document workflows, management reporting, and financial integration.

> This repository is a public portfolio. It does **not** contain customer source
> code, production configuration, credentials, tenant identifiers, operational
> data, or proprietary templates. The runnable example is a clean-room sample
> created specifically for this repository.

## What I have built

| Case study | Business problem | Engineering focus | Representative stack |
|---|---|---|---|
| Professional-services workplace | Projects, contracts, resource planning, timesheets, leave, capacity, and management reporting in one governed workspace | Multi-role authorization, immutable imports, audit trails, idempotent writes, PostgreSQL recovery | React, TypeScript, Fastify, PostgreSQL, Microsoft Entra ID, Playwright |
| Independence and conflict workflow | Controlled declarations, engagement lifecycle, evidence, and formal workbooks | Server-side policy, evidence retention, deterministic Office/PDF generation, tenant-bound identity | .NET 10, React, TypeScript, Azure SQL, Entra ID, SharePoint, PDFsharp |
| External confirmation workflow | Correlate outbound requests and inbound evidence through a shared mailbox | Draft-first delivery, immutable message identifiers, MIME evidence, lease-based workers, replay safety | .NET 10, React, Azure Functions, Microsoft Graph, SharePoint, EF Core |
| Actual-only reporting and approval | Replace manual timesheet exports with reconciled management reports | Source-to-cache reconciliation, truthful completeness controls, constrained write boundary, Excel export | Python, Streamlit, Plotly, pandas, openpyxl, OAuth/GraphQL, Docker |
| Application portfolio portal | Make internal tools discoverable without weakening each application's authorization | Independent access boundaries, privacy-preserving aggregate usage, offline-safe catalogue, release fingerprinting | Static web, Node.js, Azure Static Web Apps, Azure Functions, Playwright |
| Internal request workflows | Digitize leave, expense, certificate, and approval flows | Entra-scoped routing, PDF versioning, SharePoint records, idempotent notifications, audit history | React, TypeScript, Azure Functions, Microsoft Graph, SharePoint, Zod |
| Accounting and payment connector | Reconcile invoices, statements, payroll batches, and accounting imports | Decimal-safe allocation, segregation of duties, ISO 20022/SFTP adapters, durable jobs, unknown-outcome handling | Django, PostgreSQL, React, TypeScript, Docker Compose, SFTP, ISO 20022 |

More detail: [anonymized case studies](docs/case-studies.md).

## Reusable engineering principles

- **Fail closed on ambiguity.** Missing mappings, incomplete source periods, or
  uncertain external outcomes enter review instead of being guessed.
- **Separate facts from projections.** Actuals, contracted effort, internal
  budget, plans, and derived values retain distinct provenance.
- **Persist intent before side effects.** External messages, exports, and
  financial transfers use durable intent and idempotency records.
- **Enforce authorization server-side.** Navigation is never treated as an
  access-control boundary; roles and organizational scope are rechecked at the API.
- **Make recovery testable.** Backups, schema versions, commit-linked builds,
  health checks, and reopen verification are part of delivery.
- **Prefer explicit status.** Incomplete and externally blocked work stays
  visible instead of being promoted to a successful production claim.

## Runnable clean-room example

`examples/reconciliation_engine.py` demonstrates a small but realistic slice of
the accounting connector pattern:

1. parse monetary values with `Decimal`;
2. propose only deterministic invoice/transaction matches;
3. quarantine ambiguous or unmatched records;
4. generate stable decision identifiers for replay safety;
5. enforce a four-eyes approval rule.

Run it with the synthetic fixture:

```bash
python3 examples/reconciliation_engine.py examples/sample_input.json
```

Run the focused tests:

```bash
python3 -m unittest discover -s tests -v
```

The example uses only the Python standard library and synthetic records. It is
not extracted from any customer system and does not connect to external services.

## Scope and evidence

The case studies describe capabilities verified in the corresponding private
project documentation and package manifests. They intentionally omit customer
identity, URLs, tenant topology, secrets, documents, and deployment details.
They are not a claim that the public sample is the production implementation.

## Contact

- GitHub: [mcapostol](https://github.com/mcapostol)
- LinkedIn: [Cristian Apostol](https://www.linkedin.com/in/cristian-apostol-a0603814a/)

