import json

from fastembed import TextEmbedding

from search import search
from search_semantic import load_embeddings, search_semantic, MODEL_NAME
from hybrid import hybrid_search

KW_RATIO = 0.6
VEC_FLOOR = 0.55
OUT_PATH = "out/eval_result.txt"


def ids_of(results):
    """检索结果 → 段落号集合，例如 {11, 10}，抽 ID"""
    return {int(r["source"].split("#")[-1]) for r in results}


def relevant_of(item):
    """这道题的全部相关段落号（groups 取并集）"""
    if "groups" in item:
        out = set()
        for segs in item["groups"].values():
            out |= set(segs)
        return out
    return set(item["should_hit"])


def score_one(item, got):
    """召回率。无答案题返回 None。"""
    if "groups" in item:
        covered = sum(1 for segs in item["groups"].values() if got & set(segs))
        return covered / len(item["groups"])

    if not item["should_hit"]:
        return None                      # 无答案题，不参与召回率

    hit = len(got & set(item["should_hit"]))
    return hit / len(item["should_hit"])


def precision_one(item, got):
    """精确率 = 有用的 / 返回的。无相关段落或没返回时返回 None。"""
    rel = relevant_of(item)
    if not rel or not got:
        return None
    return len(got & rel) / len(got)


def main():
    eval_set = json.load(open("data/eval_set.json", encoding="utf-8"))
    chunks_kw = json.load(open("out/chunks.json", encoding="utf-8"))
    chunks_emb = load_embeddings()
    model = TextEmbedding(MODEL_NAME)

    totals = {"关键词": [], "向量": [], "融合": []}
    precisions = {"关键词": [], "向量": [], "融合": []}
    lines = []

    for i, item in enumerate(eval_set, start=1):
        q = item["q"]
        s_kw = ids_of(search(q, chunks_kw, KW_RATIO))
        s_vec = ids_of(search_semantic(q, chunks_emb, model, VEC_FLOOR))
        s_hyb = ids_of(hybrid_search(q, chunks_kw, chunks_emb, model))

        for name, got in (("关键词", s_kw), ("向量", s_vec), ("融合", s_hyb)):
            score = score_one(item, got)
            prec = precision_one(item, got)

            if score is None:
                lines.append(f"Q{i:<2} {name}: 无答案题，返回 {len(got)} 段"
                             + ("  ✅ 正确拒答" if not got else "  ⚠️ 误报"))
            else:
                totals[name].append(score)
                if prec is not None:
                    precisions[name].append(prec)
                prec_str = f"{prec:.2f}" if prec is not None else "  - "
                lines.append(f"Q{i:<2} {name}: 召回 {score:.2f}  精确 {prec_str}"
                             f"  (got {sorted(got)})")

    lines.append("")
    lines.append("=== 平均 ===")
    for name in totals:
        r = sum(totals[name]) / len(totals[name]) if totals[name] else 0
        p = sum(precisions[name]) / len(precisions[name]) if precisions[name] else 0
        lines.append(f"{name}：召回 {r:.2%}   精确 {p:.2%}")

    text = "\n".join(lines)
    print(text)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[已写入 {OUT_PATH}]")


if __name__ == "__main__":
    main()
