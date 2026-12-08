"""run_demo.py — 측정 엔진의 최소 실행 데모.

클론 직후 `python demo/run_demo.py` 한 명령으로:
샘플 probe 출력들을 structural scorer로 채점하고
민감도·특이도·verdict를 출력한다.

이 데모가 보여주는 것: 측정이 "느낌"이 아니라 실행 가능한 기계라는 것.
케이스 3번은 한국어 출력에서의 미발동(실제 미스)이며,
4~6번은 다른 스킬이 정답인 케이스 — 특이도를 검증한다.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "skills" / "skill-eval" / "scripts"))
from score_trials import detect_activation

def main() -> None:
    rows = [json.loads(l) for l in Path(__file__).with_name("sample_trials.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    y_hit = y_tot = n_hit = n_tot = 0
    print(f"{'case':<8} {'expected':<9} {'fired':<6} 판정")
    print("-" * 40)
    for r in rows:
        fired = detect_activation(r["output"], r["skill"])
        correct = fired == (r["expected"] == "yes")
        if r["expected"] == "yes":
            y_tot += 1; y_hit += correct
        else:
            n_tot += 1; n_hit += correct
        print(f"{r['case']:<8} {r['expected']:<9} {str(fired):<6} {'O' if correct else 'X — ' + ('미스' if r['expected']=='yes' else '오발동')}")
    sens, spec = y_hit / y_tot, n_hit / n_tot
    verdict = "PASS" if sens >= 0.8 and spec >= 0.9 else ("UNCERTAIN" if 0.75 <= sens <= 0.85 else "FAIL")
    print("-" * 40)
    print(f"민감도 {sens:.2f} ({y_hit}/{y_tot}) · 특이도 {spec:.2f} ({n_hit}/{n_tot}) → verdict: {verdict}")
    print()
    print("읽는 법: case dr-003은 진짜 미스 — 에이전트가 발동하지 않은 케이스.")
    print("dr-004~006은 qa-gate·memory-bank·red-team이 정답인 입력에서")
    print("deep-research를 오발동하지 않았으므로 특이도 1.0 — 경계 설계가 작동하는 증거.")

if __name__ == "__main__":
    main()
