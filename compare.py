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
    "园子里的山是怎么堆出来的",
    "造园时怎么选石头",
    "南方的园子和北方的差在哪",
]

OUT_PATH = "out/compare_result.txt"


def main():
    chunks_emb = load_embeddings()
    chunks_kw = json.load(open("out/chunks.json", encoding="utf-8"))
    model = TextEmbedding(MODEL_NAME)

    lines = []

    for i, q in enumerate(QUESTIONS, start=1):
        lines.append(f"【Q{i}】{q}")

        kw = search(q, chunks_kw)
        kw_str = " ".join(f"#{r['source'].split('#')[-1]}({r['score']})" for r in kw)
        lines.append(f"  关键词: {kw_str}")

        sm = search_semantic(q, chunks_emb, model)
        sm_str = " ".join(f"#{r['source'].split('#')[-1]}({r['score']:.3f})" for r in sm)
        lines.append(f"  向量  : {sm_str}")

        lines.append("")

    text = "\n".join(lines)
    print(text)

    # 自己写文件，不要用 shell 的 > 重定向：
    # Windows PowerShell 5.1 的 > 默认写 UTF-16，中文会变成一堆 NUL。
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[已写入 {OUT_PATH}]")


if __name__ == "__main__":
    main()
