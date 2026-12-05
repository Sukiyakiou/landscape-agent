import json, os
from openai import OpenAI
from dotenv import load_dotenv

from search import search

load_dotenv()

def build_prompt(question,results):
    parts = []
    for r in results:
        parts.append(f"[来源:{r['source']}\n{r['text']}]")
    context = "\n\n".join(parts)

    return f"""你是一个风景园林专业的助教。请只依据下面提供的资料回答问题。

规则：
1. 只使用资料中的信息，不要补充资料以外的知识。
2. 每条要点后面用 [来源: 文件名#编号] 标明出处。
3. 如果资料中没有相关内容，直接回答「资料中没有相关内容」，不要猜测。
4. 如果资料只能支持少数几个要点，就只答这几个，不要为了凑数量而重复同一条信息。

【资料】
{context}

【问题】
{question}"""

def call_llm(prompt):
    client = OpenAI(api_key=os.getenv("LLM_API_KEY"),
                    base_url=os.getenv("LLM_BASE_URL"))
    resp = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=[{"role":"user","content":prompt}],
        temperature=0.1,
    )
    return resp.choices[0].message.content

def main():
    chunks = json.load(open("out/chunks.json",encoding="utf-8"))
    question = "江南园林和岭南园林有什么区别"
    results = search(question,chunks)
    print(build_prompt(question,results))
    print("=" * 50)
    print(call_llm(build_prompt(question,results)))

if __name__ == "__main__":
    main()