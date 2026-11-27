# Anonymized case studies

These summaries present delivered engineering capabilities while protecting
customer confidentiality. Product names, tenant identifiers, live endpoints,
business records, and proprietary implementation details are deliberately omitted.

## 1. Professional-services operations platform

### Challenge

Unify client and project onboarding, contractual effort, team assignment,
resource planning, weekly actuals, approvals, leave, capacity, and management
reporting without turning imported source data into invented facts.

### Delivered engineering

- role- and department-scoped workflows for employees, managers, board viewers,
  administrators, and catalogue operators;
- explicit separation of contracted effort, original allocation, planning,
  actual time, approved time, and derived activity allocation;
- guarded spreadsheet import with preview, all-or-nothing validation, version
  checks, and replay receipts;
- immutable historical imports alongside native operational records;
- company calendar, personal schedule, leave, and overload controls;
- Microsoft identity bindings based on immutable identifiers rather than email
  alone;
- PostgreSQL persistence, recovery rehearsal, API/UI tests, and browser-level
  reopen verification.

### Key trade-off

Historical source anomalies remain visible and traceable. The platform refuses
to make a dashboard look complete by fabricating missing mappings or rewriting
source history.

## 2. Independence and conflict workflow

### Challenge

Turn a formal independence process into a controlled application while retaining
the structure and evidential value of required workbooks and documents.

### Delivered engineering

- .NET 10 API and React/TypeScript interface;
- Microsoft Entra authentication and tenant-scoped authorization;
- engagement lifecycle, declarations, evidence scanning, group registry, and
  contract document flows;
- controlled Excel generation through an approved cell mapping rather than
  modifying the official template indiscriminately;
- PDF output and document archiving patterns;
- separate development and production persistence boundaries, with Azure SQL
  as the production target and extensive focused test projects.

### Key trade-off

Office templates are treated as governed inputs. Automation writes only to
mapped locations, preserving layout and reviewability instead of replacing a
recognized business artifact with an unrelated custom format.

## 3. External confirmation workflow

### Challenge

Manage outbound confirmation requests and reliably associate inbound responses,
attachments, and message evidence without duplicate sends or lost audit history.

### Delivered engineering

- web application plus Microsoft Graph, shared mailbox, and SharePoint archive;
- draft-first outbound delivery, immutable message identifiers, MIME hashing,
  and deterministic evidence storage;
- idempotent correlation of incoming replies;
- atomic worker claims, leases, retry controls, and dead-letter handling;
- server-side authorization and an auditable state machine;
- production architecture based on .NET 10, Azure Functions, EF Core, React,
  Microsoft 365, and test-tenant validation gates.

### Key trade-off

An ambiguous delivery outcome is not retried blindly: the workflow reconciles
provider state first, prioritizing duplicate prevention over superficial speed.

## 4. Actual-only reporting and controlled approval

### Challenge

Replace a manual monthly export process with repeatable reporting while ensuring
that planning data never appears as actual effort.

### Delivered engineering

- Python extraction through OAuth/GraphQL with atomic period refresh;
- deduplication by source identifier and reconciliation of row counts, totals,
  and unique identifiers;
- Streamlit and Plotly reporting over validated snapshots;
- Board-ready Excel output only after completeness controls pass;
- background incremental refresh with explicit coverage status;
- a narrowly isolated, feature-flagged approval/rejection boundary with live
  preflight, organizational scope, append-only audit, and post-write verification.

### Key trade-off

Reports remain available from the latest validated snapshot while synchronization
runs independently. Staleness is displayed; it is never hidden as live data.

## 5. Application portfolio and usage portal

### Challenge

Provide one discoverable catalogue for business applications without making the
portal a universal authorization layer or overstating usage metrics.

### Delivered engineering

- responsive static catalogue with grouped navigation;
- independent application authentication preserved behind every link;
- aggregate sign-in and launch measurements with explicit semantic labels;
- privacy-conscious click events without persistent browser identifiers;
- offline-safe catalogue behavior and truthful unavailable states;
- content-hashed releases, commit fingerprints, browser verification, and
  recoverable upgrade checks.

### Key trade-off

A portal link activation is reported as a link activation, not mislabeled as a
successful login, application session, or unique user.

## 6. Internal request and document workflow

### Challenge

Digitize leave, expense, and certificate requests across several organizational
routes while preserving signed documents, decisions, and notifications.

### Delivered engineering

- React/TypeScript interface and serverless TypeScript API;
- Entra identity, Graph-based directory/mail integration, and SharePoint records;
- server-issued request numbers and versioned PDF artifacts;
- configurable routing with self-approval prevention;
- idempotent submit and notification behavior, including large-attachment paths;
- monthly XLSX reporting and explicit audit states;
- Infrastructure-as-Code validation and separate UAT/production controls.

### Key trade-off

The system distinguishes an accepted provider request from confirmed mailbox
delivery and preserves uncertain outcomes for reconciliation.

## 7. Accounting and payment connector

### Challenge

Join invoice snapshots, bank statements, approvals, payroll inputs, payment
files, and accounting imports while preventing duplicate financial effects.

### Delivered engineering

- Django/PostgreSQL API with a React/TypeScript interface and durable workers;
- private original documents and separately modeled source snapshots;
- ISO 20022 and statement processing, SFTP handover, and accounting adapters;
- Decimal-safe allocations, split and partial payments, residual visibility,
  explainable suggestions, and manual exception resolution;
- versioned approvals with preparer/approver separation;
- tenant/company isolation, HR-specific boundaries, and immutable audit;
- durable transfer intent written before external effects and explicit handling
  of unknown or partial outcomes.

### Key trade-off

A transport pickup is not treated as bank execution, and a timeout is not treated
as permission to resend. External acknowledgements must reconcile the state.

## Public/private boundary

This repository intentionally demonstrates the engineering approach rather than
publishing private source. A hiring team can inspect the runnable sample and use
these case studies to discuss architecture, failure handling, access control,
testing, and delivery decisions.
