import json

from search import search
from ask import build_prompt, call_llm

CHUNKS = json.load(open("out/chunks.json",encoding="utf-8"))

def ask_question(question):
    results = search(question, CHUNKS)
    prompt = build_prompt(question,results)
    return call_llm(prompt)

QUESTIONS = [
    "江南园林的建筑有什么特点",
    "北方园林的植物有什么特点",
    "江南园林和岭南园林有什么区别",
    "中国古典园林的地域类型各有什么特点",
    "植物养护要注意什么",
]

def main():
    for i, q in enumerate(QUESTIONS, start=1):
        print(f"\n{'=' * 60} ")
        print(f"【第 {i} 题】{q}")
        print("=" * 60)
        print(ask_question(q))

if __name__ == "__main__":
    main()