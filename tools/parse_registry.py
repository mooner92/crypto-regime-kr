#!/usr/bin/env python3
"""
md 위키의 ```yaml kw 블록을 추출해 태거 설정(build/tagger.json)을 생성한다.

단일 진실원 = wiki/**/*.md
파생물     = build/tagger.json   ← 직접 수정 금지

usage:
    python tools/parse_registry.py wiki/ --out build/tagger.json
    python tools/parse_registry.py wiki/ --check      # 검증만, 파일 미생성
"""
import argparse, json, re, sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")

BLOCK = re.compile(r"^```yaml\s+kw\s*$(.*?)^```\s*$", re.M | re.S)
FRONT = re.compile(r"\A---\s*$(.*?)^---\s*$", re.M | re.S)
WIKILINK = re.compile(r"\[\[([^\]|#]+)")

STD_COOCCUR = ["코인", "가상자산", "암호화폐", "업비트", "빗썸", "시세", "상장"]
VALID_GRADE = {"A", "B", "C", "X", "-"}


def parse_note(path: Path):
    text = path.read_text(encoding="utf-8")
    fm = {}
    if m := FRONT.search(text):
        fm = yaml.safe_load(m.group(1)) or {}
    blocks = [yaml.safe_load(b) for b in BLOCK.findall(text)]
    links = sorted(set(WIKILINK.findall(text)))
    return fm, [b for b in blocks if b], links


def normalize(block, note_id):
    """블록 하나를 키워드 레코드 리스트로 펼친다."""
    out = []
    default = block.get("grade_default")
    for it in block.get("items", []):
        # T3 프레임 시드는 구조가 다르다
        if "frame" in it:
            out.append({
                "note": note_id, "group": block.get("group"),
                "role": block.get("role"), "frame": it["frame"],
                "seeds": it["seeds"],
                "weight_title": block.get("weight_title", 1.0),
            })
            continue
        rec = {
            "note": note_id,
            "group": block.get("group"),
            "role": block.get("role", "tagger"),
            "scope": block.get("scope", "global"),
            "wave": block.get("wave"),
            "kw": it["kw"],
            "grade": it.get("grade", default or "B"),
            "era": it.get("era"),
            "status": it.get("status", block.get("status", "active")),
            "require_any": it.get("require_any"),
            "exclude_any": it.get("exclude_any"),
            "alias": it.get("alias", []),
            "ticker": it.get("ticker"),
            "compound_only": it.get("compound_only", False),
            "korea": it.get("korea", False),
            "adr": it.get("adr"),
            "note_text": it.get("note"),
        }
        # 등급 B에서 조건 미지정 → 표준 공출현 주입
        if rec["grade"] == "B" and not rec["require_any"] and not rec["exclude_any"]:
            rec["require_any"] = list(STD_COOCCUR)
            rec["cooccur_source"] = "standard"
        out.append(rec)
    return out


def validate(records):
    errs, warns = [], []
    seen = {}
    for r in records:
        if "frame" in r:
            continue
        kw, g = r["kw"], r["grade"]
        if g not in VALID_GRADE:
            errs.append(f"{r['note']}: '{kw}' 잘못된 등급 {g}")
        if g == "B" and not (r["require_any"] or r["exclude_any"]):
            errs.append(f"{r['note']}: '{kw}' 등급 B인데 공출현 조건 없음")
        if g == "C" and not (r["ticker"] or r["alias"] or r["compound_only"]
                             or r["status"] == "abandoned"):
            errs.append(f"{r['note']}: '{kw}' 등급 C인데 ticker/alias/compound_only 없음")
        if g == "A" and (r["require_any"] or r["exclude_any"]):
            warns.append(f"{r['note']}: '{kw}' 등급 A인데 조건이 있음 — B여야 하지 않나?")
        # 동일 키워드가 서로 다른 등급으로 중복 정의
        if kw in seen and seen[kw][0] != g:
            warns.append(f"'{kw}' 중복 정의: {seen[kw][1]}({seen[kw][0]}) vs {r['note']}({g})")
        seen.setdefault(kw, (g, r["note"]))
    return errs, warns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wiki", type=Path)
    ap.add_argument("--out", type=Path, default=Path("build/tagger.json"))
    ap.add_argument("--check", action="store_true", help="검증만 수행")
    a = ap.parse_args()

    records, graph = [], {}
    for p in sorted(a.wiki.rglob("*.md")):
        fm, blocks, links = parse_note(p)
        nid = fm.get("id", p.stem)
        graph[nid] = {
            "path": str(p), "title": p.stem, "type": fm.get("type"),
            "status": fm.get("status"), "version": fm.get("version"),
            "tags": fm.get("tags", []), "links": links,
        }
        for b in blocks:
            records.extend(normalize(b, nid))

    errs, warns = validate(records)
    for w in warns:
        print(f"  WARN  {w}", file=sys.stderr)
    for e in errs:
        print(f"  ERROR {e}", file=sys.stderr)

    # 끊어진 위키링크 = 아직 안 쓴 노트. 오류가 아니라 TODO다.
    titles = {g["title"] for g in graph.values()}
    dangling = sorted({l for g in graph.values() for l in g["links"]} - titles)

    searchable = [r for r in records if r.get("role") == "search"
                  and r.get("wave") == 1 and r.get("status") == "active"]
    print(f"\n노트 {len(graph)} · 레코드 {len(records)} · Wave1 검색어 {len(searchable)}")
    print(f"미작성 노트(TODO) {len(dangling)}: {', '.join(dangling[:8])}"
          + (" ..." if len(dangling) > 8 else ""))

    if errs:
        sys.exit(f"\n검증 실패: 오류 {len(errs)}건")
    if a.check:
        print("검증 통과")
        return

    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(
        {"records": records, "graph": graph, "dangling": dangling,
         "std_cooccur": STD_COOCCUR},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"생성: {a.out}")


if __name__ == "__main__":
    main()
