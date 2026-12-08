# FreeAIStack

A searchable directory of AI resources with transparent access conditions. The initial catalog covers local software; hosted free tiers are not yet included.

## Run locally

Clone this repository, run `python3 -m http.server 8000` in its root, then visit `http://localhost:8000`.

## Catalog

`data/resources.json` is the source of truth. Each entry records name, category, description, official source, software license, access type, limitations and review date. A null review date means verification is pending. Software licenses do not automatically cover model weights or hosted services.

## Validate

Run `python3 scripts/validate.py` from any directory. This checks structure, duplicate names and HTTPS source URLs, not live availability or licensing claims.

## Contribute

See CONTRIBUTING.md. Never include API keys or unsupported free-tier claims.
