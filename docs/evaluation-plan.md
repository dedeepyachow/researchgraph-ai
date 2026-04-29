# Evaluation Plan

## Retrieval evaluation

Track whether the correct paper chunk appears in top-k results.

Metrics:

- Recall@5
- Recall@10
- MRR
- nDCG

## Reranking evaluation

Check whether the reranker improves the position of relevant chunks.

Metrics:

- MRR before rerank
- MRR after rerank
- top-3 relevance

## Answer evaluation

Evaluate:

- groundedness
- citation correctness
- hallucination rate
- answer completeness

## Future dataset format

```json
{
  "question": "Which dataset was used?",
  "expected_answer_keywords": ["SQuAD", "Natural Questions"],
  "expected_source_section": "Experiments"
}
```
