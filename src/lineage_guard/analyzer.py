from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Finding:
    severity: str
    title: str
    dataset: str
    reason: str
    impact: list[str]
    recommendation: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "severity": self.severity,
            "title": self.title,
            "dataset": self.dataset,
            "reason": self.reason,
            "impact": self.impact,
            "recommendation": self.recommendation,
        }


SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def analyze_catalog(catalog: dict[str, Any]) -> dict[str, Any]:
    datasets = {item["urn"]: item for item in catalog.get("datasets", [])}
    downstream = build_downstream_index(datasets)
    findings: list[Finding] = []

    for urn, dataset in datasets.items():
        findings.extend(check_missing_owner(dataset, datasets, downstream))
        findings.extend(check_freshness(dataset, datasets, downstream))
        findings.extend(check_pii_exposure(dataset, datasets, downstream))

    ordered = sorted(findings, key=lambda item: (SEVERITY_ORDER[item.severity], item.dataset, item.title))
    return {
        "generated_at": catalog.get("generated_at"),
        "dataset_count": len(datasets),
        "finding_count": len(ordered),
        "findings": [item.to_dict() for item in ordered],
        "lineage_edges": lineage_edges(datasets),
        "summary": summarize(ordered),
    }


def build_downstream_index(datasets: dict[str, dict[str, Any]]) -> dict[str, list[str]]:
    downstream: dict[str, list[str]] = defaultdict(list)
    for urn, dataset in datasets.items():
        for upstream_urn in dataset.get("upstreams", []):
            downstream[upstream_urn].append(urn)
    return downstream


def collect_downstream(start_urn: str, downstream: dict[str, list[str]]) -> list[str]:
    seen: set[str] = set()
    queue: deque[str] = deque(downstream.get(start_urn, []))

    while queue:
        urn = queue.popleft()
        if urn in seen:
            continue
        seen.add(urn)
        queue.extend(downstream.get(urn, []))

    return sorted(seen)


def check_missing_owner(
    dataset: dict[str, Any],
    datasets: dict[str, dict[str, Any]],
    downstream: dict[str, list[str]],
) -> list[Finding]:
    if dataset.get("owner"):
        return []

    impacted = collect_downstream(dataset["urn"], downstream)
    severity = "high" if impacted else "medium"
    return [
        Finding(
            severity=severity,
            title="Dataset has no accountable owner",
            dataset=dataset["name"],
            reason="Owner is missing, so incidents and schema questions cannot be routed reliably.",
            impact=dataset_names(impacted, datasets),
            recommendation="Assign an owner in DataHub and add a steward contact before approving downstream changes.",
        )
    ]


def check_freshness(
    dataset: dict[str, Any],
    datasets: dict[str, dict[str, Any]],
    downstream: dict[str, list[str]],
) -> list[Finding]:
    freshness = dataset.get("freshness_minutes")
    sla = dataset.get("freshness_sla_minutes")
    if freshness is None or sla is None or freshness <= sla:
        return []

    impacted = collect_downstream(dataset["urn"], downstream)
    ratio = freshness / max(sla, 1)
    severity = "critical" if impacted and ratio >= 3 else "high" if impacted else "medium"
    return [
        Finding(
            severity=severity,
            title="Freshness SLA breach",
            dataset=dataset["name"],
            reason=f"Freshness is {freshness} minutes against a {sla} minute SLA.",
            impact=dataset_names(impacted, datasets),
            recommendation="Pause dependent releases, backfill the source, and write the incident note back to DataHub.",
        )
    ]


def check_pii_exposure(
    dataset: dict[str, Any],
    datasets: dict[str, dict[str, Any]],
    downstream: dict[str, list[str]],
) -> list[Finding]:
    tags = set(dataset.get("tags", []))
    fields = dataset.get("schema", [])
    has_pii = "pii" in tags or any(field.get("pii") for field in fields)
    is_public = "public" in tags or dataset.get("platform") in {"looker", "tableau"}

    if not has_pii or not is_public:
        return []

    impacted = collect_downstream(dataset["urn"], downstream)
    pii_fields = [field["field"] for field in fields if field.get("pii")]
    upstream_pii_sources = [
        datasets[urn]["name"]
        for urn in dataset.get("upstreams", [])
        if urn in datasets and dataset_has_pii(datasets[urn])
    ]
    reason = "PII fields are present on a public or BI-facing asset."
    if upstream_pii_sources:
        reason += " Upstream PII sources: " + ", ".join(upstream_pii_sources) + "."

    return [
        Finding(
            severity="critical",
            title="PII may be exposed in a public analytics asset",
            dataset=dataset["name"],
            reason=f"{reason} Fields: {', '.join(pii_fields) or 'tagged dataset'}.",
            impact=dataset_names(impacted, datasets),
            recommendation="Mask or remove PII fields, restrict access, then record the remediation note in DataHub.",
        )
    ]


def dataset_has_pii(dataset: dict[str, Any]) -> bool:
    return "pii" in set(dataset.get("tags", [])) or any(field.get("pii") for field in dataset.get("schema", []))


def dataset_names(urns: list[str], datasets: dict[str, dict[str, Any]]) -> list[str]:
    return [datasets.get(urn, {}).get("name") or urn for urn in urns]


def lineage_edges(datasets: dict[str, dict[str, Any]]) -> list[dict[str, str]]:
    edges = []
    for urn, dataset in datasets.items():
        for upstream in dataset.get("upstreams", []):
            edges.append({"from": upstream, "to": urn})
    return edges


def summarize(findings: list[Finding]) -> dict[str, int]:
    summary = {"critical": 0, "high": 0, "medium": 0, "low": 0}
    for finding in findings:
        summary[finding.severity] += 1
    return summary
