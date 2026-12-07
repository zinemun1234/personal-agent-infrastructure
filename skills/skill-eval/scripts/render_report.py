"""render_report.py — 채점 결과를 스킬별 표로 렌더.

--prev <이전 scores.json>이 주어지면 델타를 표시해
측정→수정→재측정 루프의 개선 여부를 수치로 닫는다.
개선 확인도 측정 없이는 주장일 뿐이다.
"""
import json
import sys
from pathlib import Path

def render(scores: dict, prev: dict | None = None) -> None:
    print(f"{'skill':<16} {'sens':>6} {'spec':>6} {'verdict':<10}" + (" delta" if prev else ""))
    for s, r in sorted(scores.items()):
        line = f"{s:<16} {r['sensitivity'] or 0:>6.2f} {r['specificity'] or 0:>6.2f} {r['verdict']:<10}"
        if prev and s in prev:
            d = (r["sensitivity"] or 0) - (prev[s].get("sensitivity") or 0)
            line += f" {d:+.2f}"
        print(line)

if __name__ == "__main__":
    scores = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    prev = None
    if "--prev" in sys.argv:
        prev = json.loads(Path(sys.argv[sys.argv.index("--prev") + 1]).read_text(encoding="utf-8"))
    render(scores, prev)
