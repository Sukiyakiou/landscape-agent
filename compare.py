import json

from fastembed import TextEmbedding

from search import search
from search_semantic import load_embeddings, search_semantic, MODEL_NAME

QUESTIONS = [
    "江南园林的建筑有什么特点",
    "北方园林的植物有什么特点",
    "江南园林和岭南园林有什么区别",
    "中国古典园林的地域类型各有什么特点",
    "植物养护要注意什么",
]


def main():
    chunks_emb = load_embeddings()
    chunks_kw = json.load(open("out/chunks.json", encoding="utf-8"))
    model = TextEmbedding(MODEL_NAME)

    for i, q in enumerate(QUESTIONS, start=1):
        print(f"\n【Q{i}】{q}")

        kw = search(q, chunks_kw)
        kw_str = " ".join(f"#{r['source'].split('#')[-1]}({r['score']})" for r in kw)
        print(f"  关键词: {kw_str}")

        sm = search_semantic(q, chunks_emb, model)
        sm_str = " ".join(f"#{r['source'].split('#')[-1]}({r['score']:.3f})" for r in sm)
        print(f"  向量  : {sm_str}")


if __name__ == "__main__":
    main()