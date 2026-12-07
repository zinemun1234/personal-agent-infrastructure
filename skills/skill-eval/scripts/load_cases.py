"""load_cases.py — 평가 케이스 로드·표본 검사.

8행 미만이거나 yes 케이스가 없는 스킬은 측정 자동 제외 —
표본 부족으로 산출된 민감도는 수치가 아니라 노이즈다.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

MIN_ROWS = 8

def load(csv_path: str, skill: str | None = None) -> None:
    rows = list(csv.DictReader(open(csv_path, encoding="utf-8")))
    per = Counter(r["skill"] for r in rows)
    print(f"{'skill':<16} {'rows':>5} {'yes':>4} {'types':<28} 판정")
    for s, n in sorted(per.items()):
        if skill and s != skill:
            continue
        sub = [r for r in rows if r["skill"] == s]
        yes = sum(1 for r in sub if r["expected"] == "yes")
        types = sorted({r["type"] for r in sub})
        verdict = "OK" if n >= MIN_ROWS and yes else "제외(표본 부족)"
        if "implicit" not in types:
            verdict += " — implicit 없음: 실사용 대표성 부족 경고"
        print(f"{s:<16} {n:>5} {yes:>4} {str(types):<28} {verdict}")

if __name__ == "__main__":
    load(sys.argv[1] if len(sys.argv) > 1 else "evals/prompts.csv",
         sys.argv[sys.argv.index("--skill") + 1] if "--skill" in sys.argv else None)
