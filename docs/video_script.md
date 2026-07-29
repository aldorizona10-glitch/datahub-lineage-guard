# Demo Video Script

Target length: under 3 minutes.

## 0:00 - 0:20

Show the project title: DataHub Lineage Guard.

Say: "This is an agentic data reliability reviewer for the Build with DataHub Agent Hackathon. It uses DataHub-style context such as ownership, tags, freshness, schema, and lineage to find operational and privacy risks."

## 0:20 - 0:55

Show `data/sample_metadata.json`.

Say: "The demo catalog contains raw customer events, billing events, a customer 360 table, an executive dashboard, and ML churn features. These assets are connected through lineage so the agent can reason about downstream blast radius."

## 0:55 - 1:25

Run:

```bash
python3 app.py report
```

Say: "The agent detects six findings: PII exposure in a public BI asset, freshness SLA breaches, and an ownerless finance source. Each finding includes severity, reason, impact, and remediation guidance."

## 1:25 - 2:15

Open:

```text
http://127.0.0.1:8765
```

Say: "The dashboard gives judges a quick way to inspect the risk summary, prioritized findings, and lineage edges. The highest value is that the agent does not just flag a table. It explains which downstream dashboard and ML features are affected."

## 2:15 - 2:45

Show `src/lineage_guard/datahub_client.py`.

Say: "The project includes a DataHub GraphQL adapter. With DATAHUB_GMS_URL and DATAHUB_TOKEN, the same analyzer can read datasets, owners, tags, and schemas from a real DataHub instance. The next step is packaging this as a DataHub Skill or MCP-compatible tool and writing remediation notes back to DataHub."

## 2:45 - 3:00

Say: "This fits Agents That Do Real Work because it turns DataHub context into concrete incident triage actions for data platform teams."
