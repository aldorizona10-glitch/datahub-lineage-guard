# DataHub Hackathon Submission Notes

## Project title

DataHub Lineage Guard

## Tagline

An agentic data reliability reviewer that uses DataHub context to find stale, ownerless, or privacy-risky assets before they break downstream teams.

## What it does

Lineage Guard scans DataHub-style metadata and produces prioritized findings with reason, impact, and recommended remediation. The app demonstrates how an agent can use catalog context before acting instead of guessing from table names or isolated schemas.

## Built with

- Python standard library
- DataHub GraphQL API adapter
- DataHub-style metadata model
- HTML, CSS, JavaScript dashboard
- Apache 2.0 open-source license

## Judging alignment

- Use of DataHub: Reads and reasons over catalog context: datasets, schemas, ownership, tags, lineage, and freshness.
- Technical execution: Runs locally with no dependencies and exposes both CLI and web dashboard output.
- Originality: Focuses on agentic incident triage and downstream blast radius rather than generic catalog browsing.
- Real-world usefulness: Data platform teams need this before approving schema changes, incident responses, and ML feature releases.
- Submission quality: Includes runnable commands, demo data, and a video-ready storyline.

## Next build step before final submission

Connect live DataHub lineage and freshness extraction, then write findings back as DataHub assertions, tags, glossary terms, or structured notes.

## Devpost links to prepare

- Public repo URL: create from this folder after pushing to GitHub.
- Demo URL: use the public repo if not hosting the app.
- Video URL: upload the under-3-minute demo to YouTube or Vimeo with public visibility.
