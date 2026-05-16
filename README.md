
# AI Video Translation Content Intent Dataset

This repository is designed as a publishable dataset repo, not as an internal delivery folder. The data maps page intent, language coverage, pricing facts, FAQ topics, use cases, and content opportunities around AI video translation, AI dubbing, subtitle translation, YouTube localization, TikTok localization, Shorts translation, and credit-based pricing.

## What this repository contains

- Public page inventory for the main navigation and product-entry pages
- Public language selector coverage
- Public pricing and credit-system references
- Paraphrased FAQ and explanatory statements
- Use-case records tied to page positioning
- A larger derived content-intent table for content planning and landing-page support
- Topic-cluster summaries for downstream SEO or content operations

## Dataset scope

- `site_page_inventory.csv`: 8 rows
- `language_support_public_web.csv`: 31 rows
- `pricing_reference_public_web.csv`: 13 rows
- `faq_library_public_web.csv`: 24 rows
- `use_case_library_public_web.csv`: 49 rows
- `content_intent_records.csv`: 378 rows
- `topic_cluster_summary.csv`: 37 rows

## Repository structure

```text
ai-video-translation-content-intent-dataset/
  data/
  docs/
  examples/
  scripts/
  README.md
  LICENSE
  CITATION.cff
```

## Primary files

- `data/content_intent_records.csv`
- `data/content_intent_records.jsonl`
- `data/site_page_inventory.csv`
- `data/language_support_public_web.csv`
- `data/pricing_reference_public_web.csv`
- `data/faq_library_public_web.csv`
- `data/use_case_library_public_web.csv`
- `data/topic_cluster_summary.csv`
- `data/data_dictionary.csv`
- `data/sample_statistics.csv`
- `data/schema.json`

## Intended uses

- Content planning for AI video translation landing pages
- FAQ expansion tied to actual product-page themes
- Structured prompt input for content operations
- Topic clustering for localization, dubbing, subtitles, and pricing workflows
- Internal market-research support for multilingual video tools

## Boundaries

- This is not search-console export data
- This is not private analytics data
- This is not a log of real user queries
- This is not a repository of third-party subtitles, video, or audio

The primary content-intent table is derived from public page themes and commercially plausible query formulations. It is useful as a planning dataset, not as a measurement dataset.

## Quick preview

Example record shape from `data/content_intent_records.csv`:

- `page_slug`: suggested destination page
- `target_language`: language tied to the query pattern
- `query`: search-style phrasing
- `intent_class`: transactional, how-to, comparison, pricing, and related intent buckets
- `funnel_stage`: top, middle, or bottom
- `audience_segment`: creator, marketer, seller, educator, researcher, team, and similar segments
- `matching_feature`: the product capability that best matches the intent

## Documentation

- [`docs/methodology.md`](docs/methodology.md)
- [`docs/rights_and_provenance.md`](docs/rights_and_provenance.md)
- [`docs/project_context.md`](docs/project_context.md)
- [`docs/quality_control.md`](docs/quality_control.md)

## Example usage

See [`examples/load_with_pandas.py`](examples/load_with_pandas.py) for a minimal example.
