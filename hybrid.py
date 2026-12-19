from search import search
from search_semantic import search_semantic

KW_RATIO = 0.6
VEC_FLOOR = 0.55
RRF_K = 10


def rrf(keyword_results, vector_results, k=RRF_K):
    """倒数排名融合：不看分数，只排名次。"""
    scores = {}

    for rank, r in enumerate(keyword_results, start=1): 
        scores[r["source"]] = scores.get(r["source"], 0) + 1 / (k + rank)

    for rank, r in enumerate(vector_results, start=1):
        scores[r["source"]] = scores.get(r["source"], 0) + 1 / (k + rank)

    return sorted(scores.items(), key=lambda kv: kv[1], reverse=True)


def hybrid_search(question, chunks_kw, chunks_emb, model, top_k=5):
    kw = search(question, chunks_kw, KW_RATIO)
    vec = search_semantic(question, chunks_emb, model, VEC_FLOOR)

    text_of = {c["source"]: c["text"] for c in chunks_kw}
    merged = rrf(kw, vec)

    return [
        {"score": s, "source": src, "text": text_of[src]}
        for src, s in merged[:top_k]
    ]