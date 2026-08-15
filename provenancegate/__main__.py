import argparse
import json

from .gate import evaluate

DEMO = {"artifact_id": "AF-DEMO-001", "source": "alphafold-db", "source_version": "AFDB-v6", "content_hash": "sha256:" + "a" * 64, "metadata_hash": "sha256:" + "b" * 64, "model_version": "alphafold3", "pipeline_version": "pipeline-2026.01", "dependencies": ["uniprot-2025_03", "bfd-2024"]}


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic provenance continuity gate")
    parser.add_argument("--json", dest="payload")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    result = evaluate(DEMO if args.demo or not args.payload else json.loads(args.payload))
    print(json.dumps(result.as_dict(), indent=2, sort_keys=True))
    return 0 if result.status == "PROVENANCE_COMPLETE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
