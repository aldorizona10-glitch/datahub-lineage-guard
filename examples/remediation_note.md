# Remediation Note Example

## Critical: PII may be exposed in a public analytics asset

Dataset: `exec.revenue_dashboard`

Reason: PII fields are present on a public or BI-facing asset. Upstream PII source: `prod.analytics.customer_360`. Field: `email`.

Recommended action: Mask or remove PII fields, restrict access, then record the remediation note in DataHub.

## Critical: Freshness SLA breach

Dataset: `prod.raw.billing_events`

Reason: Freshness is 210 minutes against a 45 minute SLA.

Downstream impact:

- `exec.revenue_dashboard`
- `prod.analytics.customer_360`
- `prod.ml.churn_features`

Recommended action: Pause dependent releases, backfill the source, and write the incident note back to DataHub.
