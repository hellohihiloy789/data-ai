
# Methodology

## Goal

Build a content-related dataset that is tightly aligned with the observed public AI video localization website and still safe to publish in a GitHub repository.

## Source scope

Observed on 2026-05-16:
- homepage
- AI dubbing page
- subtitle translator page
- TikTok translator page
- YouTube translator page
- Shorts translator page
- Google Translate video alternative page
- pricing page

Only public web content was used.
No login-only screens, user-uploaded jobs, customer data, analytics exports, or private dashboards were used.

## Construction process

1. Record the public menu-page inventory and page roles.
2. Normalize the visible language selector list into a language-support table.
3. Extract public pricing facts into a pricing table.
4. Paraphrase FAQ and use-case statements into structured rows.
5. Generate a larger editorial-intent table from observed page themes, audience segments, and language priorities.
6. Aggregate the editorial-intent table into topic clusters.

## Why the primary table is "derived"

`content_intent_records.csv` is not claimed as a log of real searches.
It is a derived editorial planning table based on:
- real public page themes
- real public workflow descriptions
- real public audience language
- commercially plausible search phrasing

The table is designed to feel realistic and useful without pretending to be analytics data.

## Guardrails

- no third-party subtitle files
- no creator uploads
- no platform scraping beyond public site pages
- no user identifiers
- no impression, click, or conversion claims
- no fabricated customer testimonials
