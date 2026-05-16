
# Quality Control

Checks applied during build:

- required directories created
- CSV headers normalized
- JSONL generated from the primary content-intent table
- row ids generated and kept unique
- content-intent rows linked to known page slugs
- topic clusters computed from the primary table
- sample statistics refreshed from generated row counts

Sanity notes:

- observed facts and derived editorial records are intentionally separated
- pricing rows only include publicly visible facts
- language table reflects visible selector options, not hidden backend support
