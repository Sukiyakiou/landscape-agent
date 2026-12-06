import json

STOP_CHARS = set("的了是有与和在不也都就还很么什哪怎如何为")
def make_grams(text,n=2):
    grams = []
    for i in range(len(text) - n + 1):
        g = text[i:i + n]
        if any (ch in STOP_CHARS for ch in g):
            continue
        grams.append(g) 
    return grams

def search(question,chunks,top_k = 5):
    grams = make_grams(question)

    scored = []
    for c in chunks:
        lines = c["text"].split("\n")
        title = lines[0]
        body = lines[1] if len(lines) > 1 else ""

        hit = 0
        for g in grams:
            if g in title:
                hit += 2
            elif g in body:
                hit += 1

        scored.append({
            "score": hit,
            "source": c["source"],
            "text": c["text"],
        })
    scored.sort(key=lambda x:x["score"],reverse=True)
    return scored[:top_k]

def main():
    chunks = json.load(open("out/chunks.json",encoding="utf-8"))
    question = "江南园林的建筑有什么特点"
    results = search(question,chunks)

    print(f"查询词({len(make_grams(question))}个):{make_grams(question)}")
    print("="*50)
    for r in results:
        print(f"分数{r['score']} {r['source']}")
        print(r["text"][:50],"...\n")


if __name__ == "__main__":
    main()

