# Context-aware job search and job data quality prototypes

Job search results are only useful when the listings are valid and the recommendations fit the query. This project separates posting validation from relevance ranking, then evaluates how contextual information changes the ranking.

This is an independent, small local demonstration, not HiringCafe software, not a replica, and not affiliated with the company. All job records are fictional and their URLs are deliberately invalid. No websites were scraped, no production job data was accessed, and no personal data or LLM is used.

## Reproduce
Python 3.12 was used for the original run.
```bash
python -m venv .venv
# Activate the virtual environment on your operating system.
python -m pip install -r requirements.txt
python evaluate.py
python -m unittest -v test_pipeline
python cli.py "vector indexing semantic document relevance" --skills Python,FAISS --level junior --mode remote --salary 90000
```

## Module 1 — Job posting ingestion and quality control
- Parse local HTML snippets carrying a JobPosting JSON-LD object with custom demonstration fields. This is not a full schema.org parser and not a browser agent.
- Require IDs, titles, skills, location, dates, seniority, salary and HTTPS URLs.
- Reject expired, non-employer and malformed records. Normalize skills and remove tracking parameters.
- Deduplicate by normalized employer + posting ID; this is exact matching, not fuzzy cross-site duplicate detection.

Fixture benchmark: 76 HTML inputs = 48 valid unique postings + 12 duplicate copies + 6 expired postings + 4 agency postings + 6 invalid records (4 missing required fields, 1 malformed JSON, 1 missing metadata). All 28 seeded rejected inputs were removed; no valid fixture lost. These author-generated cases are known and do not measure live-web extraction quality or detect real ghost jobs.

## Module 2 — Context-aware search and ranking
- Fit TF-IDF on title, description, and skills. Index normalized vectors using FAISS IndexFlatIP for exact cosine-similarity search.
- Apply hard seniority, work-mode and minimum-salary constraints.
- Context score = 0.75 * text similarity + 0.22 * requested skill overlap + 0.03 * recency. Weights are illustrative and fixed before evaluation. There is no learned personalization model or neural embedding.
- Compare against title-only TF-IDF cosine similarity with identical filters. This is a deliberately simple baseline, not a production ranking system.
- Sixteen authored profiles use explicit graded relevance judgments of 2 (strong), 1 (adjacent), or 0 (not relevant). Both postings and judgments are fictional and authored for this exercise; this is a small synthetic benchmark, not held-out real user behavior. No claim about production or large-scale throughput is supported.
- NDCG@5 rewards relevant results near the top; recall@5 measures the fraction of judged-relevant postings returned in the top five; MRR@5 measures reciprocal rank of the first relevant result.

Measured results from recorded_metrics.json:
| Metric | Title-only baseline | Context ranker |
|---|---:|---:|
| NDCG@5 | 0.665 | 0.960 |
| Recall@5 | 67.7% | 94.8% |
| MRR@5 | 0.833 | 1.000 |

77 returned results checked, zero declared filter violations. Timing is local and not a scalability benchmark. These outcomes reflect author-selected synthetic examples; no independent judgments, no learned ranker, no browser scraping, no real-time infrastructure, no production monitoring.

## Test and source files
- fixtures.py: fictional postings, seeded errors and 16 evaluation profiles
- ingest.py: validation, normalization, deduplication
- search.py: FAISS retrieval, constrained ranking
- evaluate.py: reproducible metrics
- cli.py: command-line example
- test_pipeline.py: 23 unit checks (18 historical, five new edge-case tests) across ingestion, filters, ranking and determinism
- results/: exact metrics, normalized records, ranked judgments, demo, test log

## Suggested extensions
1. Reproduce results in a fresh Python environment.
2. Read each module; explain why full posting text plus skills can help relative to titles alone.
3. Add one fictional job with different skills, one duplicate, and one expired record.
4. Write two new evaluation profiles and independent relevance judgments, rerun, and record outcomes.
5. Explain why this is a small benchmark rather than production evidence.


## Backend and regression checks
`search.py` now supports exact NumPy cosine fallback when FAISS is unavailable. See `current_evaluation.txt` and `current_tests.txt` for the fresh run in this workspace; `recorded_metrics.json`, `recorded_tests.txt` and `recorded_ranking_results.json` preserve older evidence. Existing `legacy/job_search.py` remains the separate minimal reconstruction. Re-running generates the `results/` directory.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.

## Development note
The December 2026 implementation and fixture evaluations were developed with AI assistance. The ranking evidence is from those experiments; independent relevance judgments and personal reproduction remain future work.

Personal reproduction and extension tasks: [contribution record](https://github.com/varunburma01/portfolio-project-roadmap/blob/main/CONTRIBUTIONS.md#job-recommendation).
