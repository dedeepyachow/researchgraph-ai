# API Contract

## GET /health

Returns app health and active environment.

## POST /ingest/arxiv

Form fields:

- `query`: arXiv search query
- `max_results`: number of papers to fetch

## POST /ingest/upload

Form fields:

- `pdf`: PDF file

## GET /search

Query params:

- `q`: user search query

## GET /query

Query params:

- `q`: user research question

## POST /chat

JSON body:

```json
{
  "question": "What method does this paper use?"
}
```
