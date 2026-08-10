# 작업 방식 — Spec Driven Development

이 저장소에서 SDD는 개발 방법론이기 이전에 **사전등록의 코드 버전**이다.
"무엇을 만들고 무엇으로 성공을 판정하는지"를 구현 전에 동결하는 것 —
연구에서 변수와 kill 조건을 검정 전에 고정하는 것과 같은 규율이다.

## 스펙 수명주기

```
draft ──/grill──▶ grilled ──수정 반영──▶ approved(=frozen) ──▶ implemented ──▶ verified
  │                  │                        │
  └──────────────────┴────────────────────────┴──▶ void  (사유 기록 후 폐기. 삭제 금지)
```

| 상태 | 의미 | 전이 조건 |
|---|---|---|
| `draft` | 작성 중 | — |
| `grilled` | `/grill` 심문 완료, 지적사항 기록됨 | 심문 로그가 스펙 하단에 존재 |
| `approved` | **동결.** 목표·측정·kill 조건 수정 금지 | 심문 지적사항 반영 완료 |
| `implemented` | 구현 PR 머지됨 | PR이 스펙을 참조 |
| `verified` | 합격 기준 실측 통과 | 실측값이 스펙에 기입됨 |
| `void` | 폐기 | 사유가 스펙에 기록됨 |

- 스펙 번호는 `SPEC-NNNN` 연번. 파일명 `specs/SPEC-NNNN-slug.md`.
- `approved` 이후 스코프 변경은 새 스펙이다. 기존 스펙을 고치지 않는다.
- 하나의 스펙 = 하나의 검증 가능한 단위. "겸사겸사"가 들어오면 쪼갠다
  (선행 프로젝트 RJ-003의 교훈: 여러 수정을 묶어 테스트하면 원인을 못 찾는다).

## 브랜치 전략

```
main                       보호됨. PR로만 변경
├── spec/NNNN-slug         스펙 작성·심문
├── feat/NNNN-slug         스펙 구현 (스펙 approved 이후에만 생성)
├── fix/slug               버그 수정 (경미하면 스펙 생략 가능, PR 설명에 근거)
└── wiki/slug              위키 노트 추가·개정
```

PR 제목: `[SPEC-NNNN] 요약` 또는 `[wiki] 요약`. 본문에 스펙 링크 필수.

## GitHub Ruleset (저장소 소유자가 웹에서 1회 설정)

`Settings → Rules → Rulesets → New branch ruleset`:

| 항목 | 값 |
|---|---|
| Ruleset name | `protect-main` |
| Enforcement status | Active |
| Target branches | Include default branch |
| ☑ Restrict deletions | on |
| ☑ Block force pushes | on |
| ☑ Require a pull request before merging | on, **Required approvals: 0** (1인 저장소 — 자기 PR은 승인 불가) |
| ☑ Require linear history | on (권장) |

CI가 생기면 `Require status checks`에 `registry-check`를 추가한다.

## 커밋 전 체크 (pre-commit 훅이 강제)

최초 1회: `git config core.hooksPath .githooks`

훅이 하는 일:
1. staged 파일에 데이터 확장자(xls/xlsx/csv/parquet/db/jsonl)가 있으면 **커밋 거부**
2. `wiki/**.md` 변경 시 `parse_registry.py --check` 실패하면 **커밋 거부**

## Definition of Done

- [ ] 스펙 `verified` (실측값 기입) 또는 위키 노트 링크 정합
- [ ] `parse_registry.py --check` 통과
- [ ] 데이터 파일 미포함 확인
- [ ] 스펙의 "시행 횟수" 필드 갱신 (동일 데이터셋 재평가 횟수)

## 코드 구조 가시화 (Graphify)

코드베이스가 커지면(`tools/` 5개 모듈 이상 또는 Layer 1 로더 완성 시점)
[Graphify](https://github.com/Graphify-Labs/graphify)로 지식그래프를 생성해
`docs/GRAPH_REPORT.md`를 갱신한다. 지금은 파일 3개라 그래프가 무의미하므로 미실행.
설치: `pipx install graphifyy` (또는 uv). 실행: `/graphify .`
그래프 산출물(`graph.html`, `graph.json`)은 build/ 취급 — 커밋하지 않고 리포트 md만 커밋.
