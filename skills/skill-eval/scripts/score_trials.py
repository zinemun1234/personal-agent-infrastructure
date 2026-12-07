"""score_trials.py — probe 출력 원문을 structural 패턴으로 채점.

설계 원칙: 판정은 에이전트가 하지 않는다. 발동 흔적은 probe 출력의
구조적 패턴(스킬 invoke 호출·스킬명 언급 맥락)으로만 탐지한다.
패턴이 운영 환경과 다르면 캘리브레이션 게이트(90%)에서 걸러진다 —
그것이 게이트의 존재 이유다.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

INVOKE_PATTERN = re.compile(
    r'(?:skill\(.*?(?:invoke|activate)|invoking|SKILL\.md)', re.I
)


def detect_activation(raw_output: str, skill_name: str) -> bool:
    """출력 원문에서 해당 스킬의 발동 흔적을 구조적으로 탐지."""
    if skill_name not in raw_output:
        return False
    return bool(INVOKE_PATTERN.search(raw_output))


def score(trials_dir: Path) -> dict:
    per_skill = defaultdict(lambda: {"y": [0, 0], "n": [0, 0]})  # [hit, total]
    for f in sorted(trials_dir.glob("*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            t = json.loads(line)
            fired = detect_activation(t["output"], t["skill"])
            key = "y" if t["expected"] == "yes" else "n"
            per_skill[t["skill"]][key][1] += 1
            per_skill[t["skill"]][key][0] += int(fired == (key == "y"))

    report = {}
    for skill, r in per_skill.items():
        sens = r["y"][0] / r["y"][1] if r["y"][1] else None
        spec = r["n"][0] / r["n"][1] if r["n"][1] else None
        verdict = "PASS" if (sens or 0) >= 0.8 and (spec or 0) >= 0.9 else "FAIL"
        if sens and 0.75 <= sens <= 0.85:
            verdict = "UNCERTAIN"  # 경계값은 어중간한 PASS로 인정하지 않는다
        report[skill] = {"sensitivity": sens, "specificity": spec, "verdict": verdict}
    return report


if __name__ == "__main__":
    print(json.dumps(score(Path(sys.argv[1] if len(sys.argv) > 1 else "trials")),
                     ensure_ascii=False, indent=2))
