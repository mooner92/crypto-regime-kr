---
id: KW-T2A
type: registry
role: tagger
status: draft
version: 0.2
updated: 2026-08-10
tags: [키워드, 태거, 한국성]
upstream: [MOC-코퍼스정의, T1-앵커]
downstream: [번역성기사]
---

# T2a — 한국성 태그

**검색어가 아니다.** [[T1-앵커]] 로 확보한 코퍼스 **내부**에서만 작동하는 태거.

**목적**: [[번역성기사]] 판별. T2a 태그가 0개인 기사 = 글로벌 기사 받아쓰기 후보 → `is_korea_specific = false`.

이 플래그가 연구의 핵심 전제("한국어 코퍼스 = 비공개 신호")를 직접 검증한다. 번역성 비율이 높으면 전제가 약화되므로, **비율 측정 자체가 [[Stage-minus-1]] 의 필수 산출물**이다.

> T1 코퍼스 내부에서만 도는 태거이므로, `금융위`·`검찰` 같은 일반 기관명도 **문맥이 이미 크립토로 고정되어 있어** 등급 A로 안전하다. 이것이 검색어와 태거를 분리한 두 번째 이득이다.

```yaml kw
group: T2a
role: tagger
scope: within_T1
items:
  # 거래소
  - {kw: 업비트, grade: A, era: "2017.10~", cat: 거래소}
  - {kw: 빗썸,   grade: A, era: "2014~",    cat: 거래소}
  - {kw: 코인원, grade: A, era: "2014~",    cat: 거래소}
  - {kw: 코빗,   grade: A, era: "2013~",    cat: 거래소}
  - {kw: 고팍스, grade: A, era: "2017~",    cat: 거래소}
  # 기업
  - {kw: 두나무, grade: A, era: "2017~", cat: 기업}
  # 규제·제도
  - {kw: 특금법,                   grade: A, era: "2020~", cat: 규제}
  - {kw: 트래블룰,                 grade: A, era: "2021~", cat: 규제}
  - {kw: 가상자산이용자보호법,     grade: A, era: "2023~", cat: 규제}
  - {kw: 금융위,                   grade: A, cat: 규제}
  - {kw: 금감원,                   grade: A, cat: 규제}
  - {kw: 실명계좌,                 grade: A, era: "2018~", cat: 규제}
  - {kw: 닥사, grade: B, era: "2022~", require_any: [가상자산, DAXA], cat: 규제, status: candidate}
  # 시장
  - {kw: 김치프리미엄, grade: A, era: "2017~", cat: 시장}
  - {kw: 김프, grade: B, era: "2017~", require_any: [프리미엄, 시세, 거래소], cat: 시장,
     note: 오타·지명 소량 — 실측 필요}
  - {kw: 원화마켓, grade: A, era: "2017~", cat: 시장}
  # 과세
  - {kw: 가상자산 과세, grade: A, era: "2020~", cat: 과세}
```

## 파생 피처

| 피처 | 정의 | 용도 |
|---|---|---|
| `is_korea_specific` | T2a 태그 ≥ 1 | 번역성 기사 필터 |
| `korea_tag_density` | T2a 태그 수 / 본문 길이 | 한국 고유성 강도 |
| `regulation_share` | 규제 cat 태그 보유 기사 비중 (일별) | [[T3-프레임시드]] 규제 프레임과 교차검증 |
| `exchange_mention_mix` | 업비트/빗썸 언급 비율 | [[Stage-1]] 업비트 점유율 예측의 보조 변수 |

## 실측 기입란

| 검사 | 표본 | 목표 | 실측 | 일자 |
|---|---|---|---|---|
| 번역성 비율 | T1 랜덤 100건 | 측정만 | — | — |
| `김프` 정밀도 | 히트 50건 | ≥ 85% | — | — |
