import json

from fastembed import TextEmbedding

from search import search
from search_semantic import load_embeddings, search_semantic, MODEL_NAME

KW_RATIO = 0.6
VEC_FLOOR = 0.55
OUT_PATH = "out/eval_result.txt"


def ids_of(results):
    """检索结果 → 段落号集合，例如 {11, 10}，抽 ID"""
    return {int(r["source"].split("#")[-1]) for r in results}


def score_one(item, got):
    """返回这道题的得分。无答案题返回 None。"""
    if "groups" in item:
        covered = sum(1 for segs in item["groups"].values() if got & set(segs))
        return covered / len(item["groups"])

    if not item["should_hit"]:
        return None                      # 无答案题，不参与召回率

    hit = len(got & set(item["should_hit"]))
    return hit / len(item["should_hit"])


def main():
    eval_set = json.load(open("data/eval_set.json", encoding="utf-8"))
    chunks_kw = json.load(open("out/chunks.json", encoding="utf-8"))
    chunks_emb = load_embeddings()
    model = TextEmbedding(MODEL_NAME)

    totals = {"关键词": [], "向量": []}
    lines = []

    for i, item in enumerate(eval_set, start=1):
        q = item["q"]
        s_kw = ids_of(search(q, chunks_kw, KW_RATIO))
        s_vec = ids_of(search_semantic(q, chunks_emb, model, VEC_FLOOR))

        for name, got in (("关键词", s_kw), ("向量", s_vec)):
            score = score_one(item, got)

            if score is None:
                lines.append(f"Q{i:<2} {name}: 无答案题，返回 {len(got)} 段"
                             + ("  ✅ 正确拒答" if not got else "  ⚠️ 误报"))
            else:
                totals[name].append(score)
                lines.append(f"Q{i:<2} {name}: {score:.2f}  (got {sorted(got)})")

    lines.append("")
    lines.append("=== 平均命中率 ===")
    for name, arr in totals.items():
        lines.append(f"{name}：{sum(arr) / len(arr):.2%}  （{len(arr)} 题）")

    text = "\n".join(lines)
    print(text)

    # 自己写文件（UTF-8），不要用 shell 的 > 重定向
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[已写入 {OUT_PATH}]")


if __name__ == "__main__":
    main()
