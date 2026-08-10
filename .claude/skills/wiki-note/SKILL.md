---
name: wiki-note
description: 위키 노트를 규약에 맞게 생성·개정한다. frontmatter, yaml kw 블록, 위키링크, MOC 갱신, 파서 검증까지 한 번에. 인자로 노트 주제를 받는다.
---

# /wiki-note — 위키 노트 생성·개정

## 노트 규약

- 위치: `wiki/{registry,concept,decision,protocol}/` 중 성격에 맞는 곳
  - `registry/` 키워드·태거 정의 (yaml kw 블록 포함)
  - `concept/` 횡단 개념 (하나의 아이디어 = 하나의 노트)
  - `decision/` ADR — 번호는 `ADR-KNNN`, 되돌리기 어려운 결정만
  - `protocol/` 실행 절차와 합격선
- frontmatter 필수 필드: `id, type, status, version, updated, tags`
  - `status`: draft → verified/frozen → superseded. **삭제 대신 superseded.**
  - 관계는 `upstream`/`downstream`에 노트명 배열로
- 본문 내 관련 노트는 `[[노트명]]`으로 링크. **없는 노트로의 링크는 허용**
  (파서가 TODO로 집계한다) — 다만 의도적일 때만.
- 키워드·태거 정의는 반드시 ` ```yaml kw ` 블록 안에. 표로만 적으면 파서가 못 읽는다.
- 수치 주장에는 근거(실측 스크립트, 표본 크기, 일자)를 붙인다.
  실측 전 수치는 "추정"이라고 명시한다.

## 절차

1. 주제가 기존 노트와 겹치는지 확인한다 — `grep -rl` + [[MOC-코퍼스정의]] 확인.
   겹치면 새 노트 대신 기존 노트 개정을 제안한다.
2. 노트 작성. 위 규약 준수.
3. 허브 노트(MOC-코퍼스정의 또는 해당 상위 노트)에 링크를 추가한다.
4. `python3 tools/parse_registry.py wiki/ --check` 실행 — 통과 못 하면 커밋 금지.
5. 새로 생긴 dangling 링크가 있으면 사용자에게 TODO 목록으로 보고한다.

## frozen 노트를 개정해야 할 때

1. 기존 노트 `status: superseded` 로 변경 (내용은 보존)
2. 새 버전 노트 생성, frontmatter `version` 증가
3. 변경 사유가 결정이면 `decision/ADR-KNNN` 작성
4. 기존 노트를 참조하던 노트들의 링크를 점검
