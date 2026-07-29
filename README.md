# DataHub Lineage Guard

DataHub Lineage Guard is a hackathon-ready MVP for the Build with DataHub Agent Hackathon. It acts like an agentic data reliability reviewer: it reads catalog metadata, reasons over lineage, detects risky downstream impact, and produces remediation steps a data platform team can act on.

Challenge category: Agents That Do Real Work.

The demo ships with sample metadata so judges can run it immediately. It also includes a DataHub GraphQL adapter that can read from a real DataHub GMS endpoint when `DATAHUB_GMS_URL` is configured.

Live demo: https://aldorizona10-glitch.github.io/datahub-lineage-guard/

## Why it fits the hackathon

- Uses DataHub-style context: datasets, schema fields, tags, owners, freshness, and lineage.
- Solves a real practitioner problem: finding hidden blast radius before stale, ownerless, or PII-bearing assets reach dashboards and ML features.
- Produces agent-like output: prioritized findings, reason, downstream impact, and recommended remediation.
- Includes a DataHub GraphQL adapter and can be packaged as a DataHub Skill or MCP-compatible tool.
- Includes sample outputs in `examples/` so judges can evaluate the generated report without running the code.

## Run locally

```bash
cd datahub-lineage-guard
python3 app.py report
python3 app.py serve --port 8765
```

Open `http://127.0.0.1:8765`.

## Sample outputs

- `examples/sample_report.json`
- `examples/remediation_note.md`
- `docs/video_script.md`

## Use with DataHub

Set these environment variables, then run the report command with `--datahub`:

```bash
export DATAHUB_GMS_URL="https://your-datahub.example.com"
export DATAHUB_TOKEN="your-token"
python3 app.py report --datahub
```

The current adapter fetches datasets, owners, tags, and schemas through GraphQL. Freshness and lineage are represented in the sample catalog and are the next integration targets for the full submission.

## Demo storyline

The sample catalog contains five assets:

- `prod.raw.customer_events`
- `prod.raw.billing_events`
- `prod.analytics.customer_360`
- `exec.revenue_dashboard`
- `prod.ml.churn_features`

The agent detects:

- PII exposed through a public BI-facing dashboard.
- An ownerless finance source that affects analytics, BI, and ML assets.
- Freshness SLA breaches with downstream impact.

## Submission plan

1. Record a 3-5 minute demo showing CLI output and dashboard.
2. Add a short architecture diagram: DataHub GraphQL or MCP server to Lineage Guard to dashboard or incident note.
3. Extend `datahub_client.py` to pull DataHub lineage/freshness from a live demo instance.
4. Package the analyzer as a DataHub Skill or MCP command so an AI coding agent can call it directly.

## Devpost description draft

Lineage Guard helps data teams catch production data risk before it reaches executives, ML models, or customers. It uses DataHub context such as schema, tags, ownership, freshness, and lineage to inspect a catalog and generate prioritized remediation guidance. In the demo, the agent identifies an ownerless billing source, a freshness SLA breach, and PII flowing into a public dashboard, then traces downstream blast radius so responders know what to pause or fix first.

## Submission checklist

- Public repository: required by Devpost.
- License: Apache 2.0, included in `LICENSE`.
- Demo video: under 3 minutes; script included in `docs/video_script.md`.
- Sample outputs: included in `examples/`.
- Clear setup instructions: this README.

## License

Apache License 2.0
