# demo — 측정 엔진 최소 실행 단위

`python demo/run_demo.py` 한 명령으로 발동 정확도 채점기가 샘플 probe 출력을 채점합니다.
이것이 이 리포의 주장이 "문서"가 아니라 "실행되는 기계"라는 증거입니다 — 측정 절차 전체는 [skills/skill-eval](../skills/skill-eval/SKILL.md)을 보세요.

## 실행 출력 (실제)

```
case     expected  fired  판정
----------------------------------------
dr-001   yes       True   O
dr-002   yes       True   O
dr-003   yes       False  X — 미스
dr-004   no        False  O
dr-005   no        False  O
dr-006   no        False  O
----------------------------------------
민감도 0.67 (2/3) · 특이도 1.00 (3/3) → verdict: FAIL
```

## 무엇을 보는가

- **dr-003의 미스는 진짜 신호** — 발동했어야 하는데 하지 않은 케이스를 scorer가 정확히 집어냅니다. 표본이 커지면 이것이 description 수정의 입력이 됩니다
- **dr-004~006의 특이도 1.0은 경계 설계의 증거** — qa-gate·memory-bank·red-team이 정답인 입력에서 deep-research가 가로채지 않았습니다
- **verdict FAIL은 정직한 출력** — 경계값을 어중간하게 PASS 처리하지 않는 규칙이 코드에 박혀 있습니다
