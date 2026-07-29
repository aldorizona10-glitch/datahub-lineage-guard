from __future__ import annotations

import json
import os
import urllib.request
from typing import Any


DATAHUB_GRAPHQL_QUERY = """
query SearchDatasets($input: SearchAcrossEntitiesInput!) {
  searchAcrossEntities(input: $input) {
    searchResults {
      entity {
        urn
        ... on Dataset {
          name
          platform { name }
          ownership {
            owners {
              owner { urn }
            }
          }
          schemaMetadata {
            fields {
              fieldPath
              type
              nullable
            }
          }
          globalTags {
            tags {
              tag { name }
            }
          }
        }
      }
    }
  }
}
"""


def load_datahub_catalog() -> dict[str, Any]:
    endpoint = os.environ.get("DATAHUB_GMS_URL")
    token = os.environ.get("DATAHUB_TOKEN")
    if not endpoint:
        raise RuntimeError("DATAHUB_GMS_URL is not set")

    graphql_url = endpoint.rstrip("/") + "/api/graphql"
    payload = {
        "query": DATAHUB_GRAPHQL_QUERY,
        "variables": {
            "input": {
                "types": ["DATASET"],
                "query": "*",
                "start": 0,
                "count": int(os.environ.get("DATAHUB_QUERY_LIMIT", "25")),
            }
        },
    }
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(
        graphql_url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        raw = json.loads(response.read().decode("utf-8"))

    if raw.get("errors"):
        raise RuntimeError(json.dumps(raw["errors"], indent=2))

    return normalize_graphql_response(raw)


def normalize_graphql_response(raw: dict[str, Any]) -> dict[str, Any]:
    results = raw.get("data", {}).get("searchAcrossEntities", {}).get("searchResults", [])
    datasets = []

    for item in results:
        entity = item.get("entity") or {}
        tags = [
            tag.get("tag", {}).get("name", "").split(":")[-1].lower()
            for tag in (entity.get("globalTags") or {}).get("tags", [])
        ]
        owners = (entity.get("ownership") or {}).get("owners", [])
        owner = owners[0].get("owner", {}).get("urn") if owners else None
        fields = []

        for field in (entity.get("schemaMetadata") or {}).get("fields", []):
            field_name = field.get("fieldPath") or "unknown"
            fields.append(
                {
                    "field": field_name,
                    "type": str(field.get("type") or "unknown"),
                    "nullable": bool(field.get("nullable", True)),
                    "pii": "email" in field_name.lower() or "ssn" in field_name.lower(),
                }
            )

        datasets.append(
            {
                "urn": entity.get("urn"),
                "name": entity.get("name") or entity.get("urn"),
                "platform": (entity.get("platform") or {}).get("name", "unknown"),
                "owner": owner,
                "freshness_minutes": None,
                "freshness_sla_minutes": None,
                "tags": [tag for tag in tags if tag],
                "schema": fields,
                "upstreams": [],
            }
        )

    return {"generated_at": None, "datasets": datasets}
