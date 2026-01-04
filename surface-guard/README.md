
# backend-surface-scanner v0.1

Defensive, non-intrusive backend & API surface scanner.

## Features
- Async HTTP (httpx)
- CVSS-like scoring
- Plugin architecture
- JWT & Rate-limit checks
- OpenAPI-aware analysis
- CI/CD ready

## Usage
```bash
python3 cli.py scan https://api.example.com --http --openapi openapi.yaml
```

## Ethics
Run only with authorization. No exploitation.
