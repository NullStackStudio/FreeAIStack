# FreeAIStack

A searchable directory of AI resources with transparent access conditions. The initial catalog covers local software; hosted free tiers are not yet included.

## Run locally

Clone this repository, run `python3 -m http.server 8000` in its root, then visit `http://localhost:8000`.

## Catalog

`data/resources.json` is the source of truth. Each entry records name, category, description, official source, software license, access type, limitations and review date. A null review date means verification is pending. Reviewed entries include `license_source`, a link to the upstream license file. Review dates record a software-license text check, not a runtime test or a guarantee of zero total cost. Software licenses do not automatically cover model weights or hosted services.

## Build a project

Select a project in the stack builder to see suggested components. Document search combines OCR, embeddings, vector storage and a model runner; integration code is not included. Use search, category and license filters to narrow the catalog. Download JSON exports the entire catalog for reuse.

## Compare tools

Use Add to comparison on up to three catalog cards. The comparison shows category, use case, license, access, limitations and official links. Search and filters do not reset selections. Remove a tool or clear the comparison to start again. Selections reset on page reload.

## Validate

Run `python3 scripts/validate.py` from any directory. This checks structure, duplicate names and HTTPS source URLs, not live availability or licensing claims.

Run `python3 -m unittest discover -s tests -v` from the repository root to execute regression tests. GitHub Actions runs both commands on pushes and pull requests. Validation checks evidence link structure, not remote availability.

## Contribute

See CONTRIBUTING.md. Never include API keys or unsupported free-tier claims.
