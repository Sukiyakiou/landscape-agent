"""把 16 段语料编码成向量，存成 out/embeddings.json。

跑一次就行。之后 search_semantic.py 直接读这个文件，不用每次重新编码。
"""

import json

from fastembed import TextEmbedding

MODEL_NAME = "BAAI/bge-small-zh-v1.5"


def main():
    # ① 读切块结果
    chunks = json.load(open("out/chunks.json", encoding="utf-8"))
    texts = [c["text"] for c in chunks]
    print(f"共 {len(texts)} 段，开始编码…")

    # ② 一次性编码整批（比循环单条快得多）
    model = TextEmbedding(MODEL_NAME)
    vectors = list(model.embed(texts))

    # ③ 把向量和原来的 id/source 拼回去
    out = []
    for c, v in zip(chunks, vectors):
        out.append({
            "id": c["id"],
            "source": c["source"],
            "text": c["text"],  
            "vector": v.tolist(),          # numpy 数组 → 普通 list，否则 json 存不了
        })

    # ④ 存（不加 indent，否则文件会大十倍）
    with open("out/embeddings.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)

    print(f"完成：{len(out)} 条，维度 {len(out[0]['vector'])}")


if __name__ == "__main__":
    main()
