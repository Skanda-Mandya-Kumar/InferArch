# InferArch

Inference roofline simulator. This is an educational baseline implementation in Python, not a hardware-validated simulator.

## Architecture

Operation count and byte traffic feed compute and bandwidth timing paths; their maximum estimates ideal overlapped latency.

```mermaid
flowchart LR
 A[Workload or request] --> B[Architecture model]
 B --> C[State or timing result]
```

## Quick start

Requires Python 3.10+; no third-party dependencies.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/InferArch.git
cd InferArch
python demo.py
python -m unittest discover -v
```

## Example

```python
from model import roofline
print(roofline(10**12,10**9,10**13,10**11))
```

## Repository layout

- `model.py`: reference model and public API.
- `demo.py`: executable example; edit inputs to explore behavior.
- `test_model.py`: deterministic reference test.
- `docs/architecture.md`: broader planned architecture and metrics.
- `.github/workflows/tests.yml`: automated unit-test workflow.

## Limitations and future work

No transformer layer scheduler, tiling or KV cache timing yet. No benchmark or hardware validation is claimed. The architecture document describes the broader intended scope, not implemented features.
