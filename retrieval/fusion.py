def reciprocal_rank_fusion(result_lists, k=60):
    scores, doc_map = {}, {}
    for results in result_lists:
        for rank, doc in enumerate(results, 1):
            key = doc["content"][:120]
            scores[key]  = scores.get(key, 0) + 1 / (k + rank)
            doc_map[key] = doc
    return [doc_map[k] for k in sorted(scores, key=scores.__getitem__, reverse=True)]
