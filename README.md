# ProvenanceGate

[![CI](https://github.com/kyal102/provenancegate/actions/workflows/ci.yml/badge.svg)](https://github.com/kyal102/provenancegate/actions/workflows/ci.yml) ![python](https://img.shields.io/badge/python-3.9%2B-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![deps](https://img.shields.io/badge/dependencies-stdlib--only-blue)

**Keep the source, version, hash and dependency chain attached to a scientific AI artifact.**

```bash
python -m provenancegate --demo
```

ProvenanceGate checks that a scientific artifact declares its source, release/version, content hash, metadata hash, model/pipeline versions and upstream dependency list. Missing provenance abstains; malformed continuity blocks.

It does not authenticate a provider, validate a structure, or determine whether a model output is biologically correct.

**AI proposes. Gates verify. Provenance stays attached.**
