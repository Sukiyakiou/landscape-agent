import json

# ① 读
with open("data/textbook/textbook.txt", "r", encoding="utf-8") as f:
    text = f.read()

# ② 切
paragraphs = text.split("\n\n")

# ③ 清理
cleaned = []
for p in paragraphs:
    p = p.strip()         # 去首尾空白
    if p:                 # 空的就不要
        cleaned.append(p)

# ④ 组装
chunks = []
for i, p in enumerate(cleaned, start=1):
    chunks.append({
        "id": i,
        "source": f"textbook.txt#{i}",
        "text": p,
    })

# ⑤ 存
with open("out/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print(f"共 {len(chunks)} 段")