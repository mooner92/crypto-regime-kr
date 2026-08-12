# 논문 전략

## 왜 3편인가

본 검정(P1)의 결과는 불확실하지만, **방법론 기여 2편은 결과와 무관하게 성립한다.**
이 분리가 프로젝트의 보험이다 — P1이 음의 결과여도 P2·P3은 그대로 나온다.

| | 제목(가제) | 결과 의존 | 상태 |
|---|---|---|---|
| **P1** | Do Korean News Frames Predict the Kimchi Premium? A Pre-Registered Test | ⚠️ 의존 | 골격 작성됨 |
| **P2** | Hindsight Leakage in LLM-Labeled Historical Text ([[CHK-006]]) | ❌ 무관 | 계획 |
| **P3** | News Archives Are Not Point-in-Time ([[CHK-007]]) | ❌ 무관 | 계획 |

**P2·P3은 P1이 실패해도 살아남는다.** 오히려 P1의 신호가 약할수록 P2의
(A)−(B) 갭이 선명해진다 — 누출이 없어야 할 곳에서 결과가 좋아 보이면
그 자체가 누출의 증거다.

## 투고 대상

| 논문 | 1순위 | 2순위 | 비고 |
|---|---|---|---|
| P1 | 국내 학회 (한국증권학회지·금융공학연구) | Finance Research Letters | 한국어 각도가 기여로 인정받기 쉽고 심사 주기가 짧다 |
| P2 | IEEE Access · 정보과학회논문지 | *ACL 계열 workshop | 방법론 기여. 언어·도메인 무관하게 이동 |
| P3 | 국내 학회 → 확장 후 국제 | Journal of Behavioral and Experimental Finance | 데이터 인프라 논문 |

**P1을 국내로 잡는 이유**: 김치프리미엄·한국 언론 지형은 국내 심사자에게
배경 설명 없이 통하지만 해외에서는 그것부터 설명해야 한다. 심사 주기가
짧아 피드백 루프가 빠른 것도 크다.

## 스타일 — IMRaD + IEEE 관행 2종

경험적 금융의 IMRaD에 소프트웨어공학·IEEE 계열 관행 둘을 얹는다:

1. **명시적 기여 목록** — Introduction 말미에 C1~C4로 번호를 매겨 나열
2. **Threats to Validity 절** — Internal / External / Construct / Conclusion 4분류

두 번째가 이 연구에 특히 잘 맞는다. [[가변아카이브]]·[[CHK-006]]·생존편향·
표본 한계를 이미 문서로 관리하고 있어서 그 내용이 그대로 절이 된다.
**숨겨야 할 약점을 구조화된 절로 먼저 내놓는 것**이 이 논문의 신뢰도 전략이다.

## 사전등록의 이점 — 지금 쓸 수 있는 분량

[[ADR-K004-검정설계]]가 가설·부호·측정·합격선·kill 조건을 전부 동결했으므로
**Methods를 데이터 수집 전에 완성할 수 있다.** 보통은 불가능한 일이다.

| 절 | 지금 쓸 수 있는가 |
|---|---|
| Abstract | 결과 자리만 비움 |
| I. Introduction | **완전** |
| II. Related Work | 골격 O, 인용은 문헌조사 필요 |
| III. Data | **완전** (실측치 확보됨) |
| IV. Methodology | **완전** (사전등록) |
| V. Results | 데이터 대기 |
| VI. Discussion | 대기 |
| VII. Threats to Validity | **완전** |
| VIII. Conclusion | 틀만 |

→ **약 60%를 데이터 도착 전에 확정할 수 있다.**

## 문서 구성

- `P1-OUTLINE.md` — 절별 명세: 목적·내용·분량·상태·블로커·출처
- `P1-DRAFT.md` — 지금 쓸 수 있는 절의 실제 초안
- `P2-PLAN.md` · `P3-PLAN.md` — 방법론 논문 2편 계획
