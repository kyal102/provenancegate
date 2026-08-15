from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional

SCHEMA_VERSION = "provenancegate-schema-v0.1"
REQUIRED = ("artifact_id", "source", "source_version", "content_hash", "metadata_hash", "model_version", "pipeline_version", "dependencies")


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(value: Any) -> str:
    return "sha256:" + hashlib.sha256(_canonical(value).encode()).hexdigest()


@dataclass(frozen=True)
class GateResult:
    status: str
    gate: str
    schema_version: str
    artifact_id: Optional[str]
    reasons: List[str]
    provenance_digest: str
    limitations: List[str]

    def as_dict(self) -> Dict[str, Any]:
        return asdict(self)


def evaluate(artifact: Dict[str, Any]) -> GateResult:
    reasons: List[str] = []
    artifact_id = artifact.get("artifact_id") if isinstance(artifact.get("artifact_id"), str) else None
    for field in REQUIRED:
        if field not in artifact or artifact[field] in (None, "", []):
            reasons.append(f"MISSING_{field.upper()}")
    if artifact.get("content_hash") and not str(artifact["content_hash"]).startswith("sha256:"):
        reasons.append("CONTENT_HASH_NOT_SHA256")
    if artifact.get("metadata_hash") and not str(artifact["metadata_hash"]).startswith("sha256:"):
        reasons.append("METADATA_HASH_NOT_SHA256")
    dependencies = artifact.get("dependencies")
    if dependencies is not None and not isinstance(dependencies, list):
        reasons.append("DEPENDENCIES_NOT_A_LIST")
    if artifact.get("source") and artifact.get("source_version") and artifact.get("source") == artifact.get("source_version"):
        reasons.append("SOURCE_AND_VERSION_COLLIDE")
    status = "PROVENANCE_COMPLETE" if not reasons else ("ABSTAIN" if any(reason.startswith("MISSING") for reason in reasons) else "BLOCK")
    return GateResult(status, "ProvenanceGate", SCHEMA_VERSION, artifact_id, reasons, digest({key: artifact.get(key) for key in REQUIRED}), ["Checks declared provenance continuity; it does not authenticate an external provider or prove scientific truth."])
