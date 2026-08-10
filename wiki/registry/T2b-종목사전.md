---
id: KW-T2B
type: registry
role: tagger
status: draft
version: 0.2
updated: 2026-08-10
tags: [키워드, 태거, 종목]
upstream: [MOC-코퍼스정의, 모호성등급, 괄호티커패턴]
downstream: [PIT유니버스, Stage-2]
---

# T2b — 종목 사전

**검색어가 아니다.** [[T1-앵커]] 코퍼스 내부 태거. 기사 → 종목 매핑을 만들어 [[Stage-2]] 횡단면 검정의 패널을 구성한다.

> **이 목록은 시드다.** 전체 유니버스는 [[PIT유니버스]] 규칙에 따라 업비트 KRW 상장·상폐 공지 크롤링으로 point-in-time 생성한다. 여기 47종은 (a) 고위험 모호어와 (b) 한국 프로젝트를 우선 수록한 것이다.

**신규 종목 기본규칙**: 기본 등급 `B` + [[모호성등급#표준-공출현]] → 한국어 일반어와 충돌 시 `C`로 격상. 이 규칙 덕에 앞으로 상장되는 종목도 레지스트리 수정 없이 흡수된다.

## 등급 A — 단독 태깅 안전

```yaml kw
group: T2b
role: tagger
scope: within_T1
grade_default: A
items:
  - {kw: 이더리움,       era: "2016~"}
  - {kw: 비트코인캐시,   era: "2017~"}
  - {kw: 이더리움클래식, era: "2016~"}
  - {kw: 라이트코인,     era: "2013~"}
  - {kw: 도지코인,       era: "2021~", note: "'도지' 단독은 C — 복합어만"}
  - {kw: 시바이누,       era: "2021~"}
  - {kw: 솔라나,         era: "2021~"}
  - {kw: 에이다,         era: "2017~", note: 인명 소량 — 실측}
  - {kw: 카르다노,       era: "2017~"}
  - {kw: 폴카닷,         era: "2020~"}
  - {kw: 클레이튼,       era: "2019~2024", korea: true}
  - {kw: 카이아,         era: "2024~", korea: true, note: 클레이튼 승계}
  - {kw: 위믹스,         era: "2020~", korea: true, note: 상폐→재상장 이력}
  - {kw: 체인링크,       era: "2019~"}
  - {kw: 아발란체,       era: "2021~", note: 눈사태 의미 소량 — 실측}
  - {kw: 페이코인,       era: "2019~2023", korea: true, note: 상폐 후에도 패널 유지}
  - {kw: 스텔라루멘,     era: "2017~"}
  - {kw: 비체인,         era: "2018~"}
  - {kw: 칠리즈,         era: "2021~"}
  - {kw: 엑시인피니티,   era: "2021~"}
  - {kw: 디센트럴랜드,   era: "2021~"}
  - {kw: 메디블록,       era: "2018~", korea: true}
  - {kw: 아비트럼,       era: "2023~"}
  - {kw: 이오스,         era: "2018~", note: 화장품 브랜드 소량 — 실측}
```

## 등급 B — 공출현 조건부

`require_any` 미지정 시 [[모호성등급#표준-공출현]] 적용:
`코인 OR 가상자산 OR 암호화폐 OR 업비트 OR 빗썸 OR 시세 OR 상장`

```yaml kw
group: T2b
role: tagger
scope: within_T1
grade_default: B
items:
  - {kw: 리플,   era: "2014~", note: "물결·파장('리플 효과') 충돌"}
  - {kw: 테라,   era: "2019~", exclude_any: [맥주, 하이트진로, 소주], adr: ADR-K001}
  - {kw: 루나,   era: "2019~", require_any: [테라, 코인, 폭락, 권도형], adr: ADR-K001}
  - {kw: 트론,   era: "2018~", note: 영화 충돌}
  - {kw: 코스모스, era: "2019~"}
  - {kw: 아톰,   era: "2019~"}
  - {kw: 니어,   era: "2022~"}
  - {kw: 수이,   era: "2023~"}
  - {kw: 앱토스, era: "2022~"}
  - {kw: 퀀텀,   era: "2017~", note: 양자역학 충돌}
  - {kw: 네오,   era: "2017~"}
  - {kw: 폴리곤, era: "2021~", note: 도형·게임사 충돌}
  - {kw: 매틱,   era: "2021~"}
  - {kw: 옵티미즘, era: "2022~"}
  - {kw: 온톨로지, era: "2018~", note: 철학용어 충돌}
  - {kw: 마나,   era: "2021~", note: 게임용어 충돌}
```

## 등급 C — 복합어 / [[괄호티커패턴]] 만

일반어에 **완전히 지배당한** 종목들. 단독 문자열 매칭은 금지.

```yaml kw
group: T2b
role: tagger
scope: within_T1
grade_default: C
items:
  - {kw: 스팀,     era: "2017~", ticker: STEEM, alias: [스팀코인],     conflict: 밸브 스팀 게임플랫폼}
  - {kw: 샌드박스, era: "2021~", ticker: SAND,  alias: [더샌드박스],   conflict: 규제 샌드박스}
  - {kw: 왁스,     era: "2020~", ticker: WAXP,                        conflict: 가수 왁스·왁싱}
  - {kw: 엔진코인, era: "2019~", ticker: ENJ,   compound_only: true,  conflict: "'엔진' 일반어"}
  - {kw: 밀크,     era: "2020~", ticker: MLK,   alias: [밀크코인],     conflict: 우유, korea: true}
  - {kw: 헌트,     era: "2020~", ticker: HUNT,                        conflict: 영화 헌트(2022), korea: true}
  - {kw: 스톰엑스, era: "2018~", ticker: STMX,  compound_only: true}
  - {kw: 아이콘,   era: "2017~", ticker: ICX,   conflict: 일반어 완전지배, korea: true}
  - {kw: 링크,     era: "2021~", ticker: FNSA,  conflict: 일반어 완전지배, korea: true}
  - {kw: 리스크,   era: "2017~", ticker: LSK,   conflict: 일반어 완전지배}
  - {kw: 보라,     era: "2020~", ticker: BORA,  conflict: 색상, korea: true}
  - {kw: 미르,     era: "2021~", ticker: MIR,   conflict: "위메이드 게임 미르4 — 크립토 인접이라 더 위험",
     status: manual_review}
  - {kw: 봄,   ticker: BOM,  status: abandoned, note: "태깅 포기 → news_coverage=NA"}
  - {kw: 온다, ticker: ONDA, status: abandoned, note: "〃"}
```

> **`status: abandoned` 는 패널 제외가 아니다.** `news_coverage = NA` 로 유지한다.
> "뉴스 피처 없음"과 "종목 없음"은 다른 정보이며, 후자로 처리하면 [[PIT유니버스]] 가 깨진다.

## T2c — 사건·인물

[[CHK-006]] 마스킹 1순위 대상. 사건연구(event study)용.

```yaml kw
group: T2c
role: tagger
scope: within_T1
items:
  - {kw: 권도형,        grade: A, era: "2022~", event: 테라루나}
  - {kw: 신현성,        grade: B, era: "2022~", require_any: [테라], event: 테라루나}
  - {kw: 샘 뱅크먼프리드, grade: A, era: "2022~", alias: [SBF], event: FTX}
  - {kw: 일론 머스크,   grade: B, era: "2021~", require_any: [도지, 비트코인], event: 밈}
  - {kw: 박상기,        grade: B, era: "2018",  event: 2018규제국면}
```

## 실측 기입란

| 종목 | 표본 | 목표 | 실측 | 일자 |
|---|---|---|---|---|
| 테라 | 50건 (2022-05 포함) | ≥ 85% | — | — |
| 루나 | 50건 | ≥ 85% | — | — |
| 리플 | 50건 | ≥ 85% | — | — |
| 스팀 | 50건 | ≥ 85% | — | — |
| 샌드박스 | 50건 | ≥ 85% | — | — |
