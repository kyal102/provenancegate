import unittest

from provenancegate import evaluate


BASE = {"artifact_id": "AF-1", "source": "alphafold-db", "source_version": "AFDB-v6", "content_hash": "sha256:" + "a" * 64, "metadata_hash": "sha256:" + "b" * 64, "model_version": "alphafold3", "pipeline_version": "pipeline-2026.01", "dependencies": ["uniprot-2025_03"]}


class ProvenanceGateTests(unittest.TestCase):
    def test_complete_provenance(self):
        self.assertEqual(evaluate(BASE).status, "PROVENANCE_COMPLETE")

    def test_missing_dependency_state_abstains(self):
        self.assertEqual(evaluate({**BASE, "dependencies": []}).status, "ABSTAIN")

    def test_bad_hash_blocks(self):
        result = evaluate({**BASE, "metadata_hash": "not-a-hash"})
        self.assertEqual(result.status, "BLOCK")
        self.assertIn("METADATA_HASH_NOT_SHA256", result.reasons)


if __name__ == "__main__":
    unittest.main()
