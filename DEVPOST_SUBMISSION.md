# Devpost Submission

## Project name

DataHub Lineage Guard

## Challenge category

Agents That Do Real Work

## Elevator pitch

An agentic data reliability reviewer that uses DataHub context to find stale, ownerless, or privacy-risky assets before they break downstream teams.

## Project description

DataHub Lineage Guard helps data teams catch production data risk before it reaches executives, ML models, or customers. It uses DataHub context such as schema, tags, ownership, freshness, and lineage to inspect a catalog and generate prioritized remediation guidance.

The agent detects missing owners, freshness SLA breaches, and PII flowing into public or BI-facing assets. For each issue, it explains the severity, reason, downstream impact, and recommended remediation. In the demo, the agent identifies an ownerless billing source, a freshness SLA breach, and PII flowing into a public dashboard, then traces downstream blast radius so responders know what to pause or fix first.

## Inspiration

Data teams often discover ownership gaps, stale tables, or PII exposure only after dashboards, ML features, or downstream teams are already affected. I wanted to build an agent that uses DataHub context before taking action, so it can reason over lineage and identify blast radius instead of looking at isolated datasets.

## What it does

DataHub Lineage Guard scans DataHub-style metadata and produces prioritized agent findings. It detects missing owners, freshness SLA breaches, and PII flowing into public or BI-facing assets. For each issue, it explains the reason, downstream impact, and recommended remediation.

## How I built it

I built a Python analyzer that reads catalog metadata containing datasets, schema fields, ownership, tags, freshness, and lineage edges. The analyzer builds a downstream lineage graph, runs reliability and privacy checks, then returns a JSON risk report. I also built a lightweight web dashboard and a DataHub GraphQL adapter for connecting to a real DataHub GMS endpoint.

## Challenges I ran into

The main challenge was making the demo useful without depending on a private production DataHub instance. I solved this by shipping realistic sample metadata while keeping the adapter layer ready for a live DataHub GraphQL endpoint.

## Accomplishments that I'm proud of

The project is runnable with no external dependencies, includes both CLI and dashboard output, and shows agent-style reasoning over real metadata concepts: ownership, PII, freshness, and downstream lineage impact.

## What I learned

I learned how DataHub context can make agents more reliable by grounding their decisions in metadata, lineage, ownership, and governance signals instead of relying only on prompts or table names.

## What's next

Next I would connect live DataHub lineage and freshness APIs, package the analyzer as a DataHub Skill or MCP-compatible tool, and write remediation notes back into DataHub as assertions, tags, or structured incident comments.

## Built with

Python, JavaScript, HTML, CSS, DataHub GraphQL API, AI agents, data lineage, metadata, JSON

## Repository

https://github.com/aldorizona10-glitch/datahub-lineage-guard

## Live demo

https://aldorizona10-glitch.github.io/datahub-lineage-guard/

## Demo instructions

Run locally:

```bash
git clone https://github.com/aldorizona10-glitch/datahub-lineage-guard.git
cd datahub-lineage-guard
python3 app.py report
python3 app.py serve --port 8765
```

Then open:

```text
http://127.0.0.1:8765
```

The live static demo is also available at:

```text
https://aldorizona10-glitch.github.io/datahub-lineage-guard/
```
