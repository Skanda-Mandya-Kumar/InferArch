# InferArch

Educational Python architecture reference model.

## Architecture and algorithm

Operations and bytes → compute and memory timing → maximum latency

```text
Operations and bytes → compute and memory timing → maximum latency
```

## Run locally

Python 3.10 or newer; standard library only.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/InferArch.git
cd InferArch
python demo.py
python -m unittest discover -v
```

## Files and configuration

- model.py: simulation API; parameters are passed through constructors or functions.
- demo.py: example workload; modify its arguments to explore the model.
- test_model.py: deterministic reference test.
- docs/architecture.md: planned broader design.
- .github/workflows/tests.yml: CI test configuration.

## Scope and limitations

Ideal overlap roofline; no transformer scheduling or KV cache model. No benchmarking or hardware validation is claimed. Broader architecture features are planned, not implemented.
