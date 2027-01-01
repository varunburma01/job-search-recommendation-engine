# Ingestion and constrained exact ranking

## Design

ingest.py parses fictional JobPosting JSON-LD and rejects invalid, expired, agency and duplicate records. search.py filters eligibility first, then ranks lexical TF-IDF similarity, skill coverage and recency. FAISS exact search and NumPy fallback share the same scoring approach.

## Reproduce

Use Python 3.12. All examples use educational data; no credentials or real personal data are required.

```sh
python -m pip install -r requirements.txt
python -m unittest -v test_pipeline
python evaluate.py
python -c "import faiss; print(faiss.__version__)"
```

## Container demo

```sh
docker build -t portfolio-demo .
docker run --rm portfolio-demo
```

## Evidence and boundaries

23 local tests include empty indexes, zero and negative limits, invalid metadata types, URL credentials and malformed ports. The existing 76-input, 16-profile benchmark is based on authored judgments, not independent users.

## Next validation

Evaluate a larger independently judged open dataset with a frozen test split; compare against stronger lexical baselines.

See [CI runs](https://github.com/varunburma01/job-search-recommendation-engine/actions) for commit-specific test and container status.
