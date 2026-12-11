import json
from search import search

from fastembed import TextEmbedding

MODEL_NAME = "BAAI/bge-small-zh-v1.5"


def load_embeddings(path="out/embeddings.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def cosine(a, b):
    dot = 0.0
    for x, y in zip(a, b):
        dot += x * y

    len_a = 0.0
    for x in a:
        len_a += x * x
    len_a = len_a ** 0.5

    len_b = 0.0
    for y in b:
        len_b += y * y
    len_b = len_b ** 0.5

    return dot / (len_a * len_b) if len_a and len_b else 0.0


def search_semantic(question, chunks, model,floor=0.55, top_k=5):
    q_vec = list(model.embed([question]))[0].tolist()

    scored = []
    for c in chunks:
        score = cosine(c["vector"], q_vec)
        scored.append({
            "score": score,
            "source": c["source"],
            "text": c["text"],
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    kept = [r for r in scored if r["score"] >= floor]
    return kept[:top_k]


def main():
    chunks_emb = load_embeddings()
    chunks_kw = json.load(open("out/chunks.json", encoding="utf-8"))
    model = TextEmbedding(MODEL_NAME)

    question = "造园时怎么选石头"
    print("【关键词】")
    for r in search(question, chunks_kw):
        print(f"  {r['score']}  {r['source']}")
    print("【向量】")
    for r in search_semantic(question, chunks_emb, model):
        print(f"  {r['score']:.4f}  {r['source']}")


if __name__ == "__main__":
    main()

        
    


