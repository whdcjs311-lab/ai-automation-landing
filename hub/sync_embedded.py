#!/usr/bin/env python3
"""허브 대시보드의 내장 JSON(data.json 사본)을 data.json 과 항상 같게 맞춘다.

hub/index.html 은 GitHub Pages 에서 그대로 열리므로 fetch 없이도 데이터를 보여주려고
`<script id="data" type="application/json">` 안에 data.json 사본을 들고 있다.
그 사본을 손으로 고치다 보면 data.json 과 어긋나 화면 값이 며칠 전 것이 되는 일이 생긴다
(2026-12-06 '할 일 12/06 그대로' 사고). 그래서 동기화를 한 명령으로 고정한다.

사용법:
    python3 hub/sync_embedded.py           # data.json → index.html 내장 JSON (갱신)
    python3 hub/sync_embedded.py --check    # 다르면 무엇이 다른지 출력하고 종료코드 1
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data.json"
HTML = HERE / "index.html"
OPEN = '<script id="data" type="application/json">'
CLOSE = "</script>"

PATTERN = re.compile(re.escape(OPEN) + r"(.*?)" + re.escape(CLOSE), re.S)


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def dumps(obj: dict) -> str:
    # 화면에서 사람이 읽지 않고 스크립트만 읽으므로 공백 없이 저장한다.
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def diff_keys(a, b, path="", out=None, limit=25):
    """서로 다른 경로만 뽑는다(값이 아니라 경로)."""
    out = [] if out is None else out
    if len(out) >= limit:
        return out
    if type(a) is not type(b):
        out.append(f"{path or 'root'} (type {type(a).__name__} != {type(b).__name__})")
        return out
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(f"{path}.{k} (embedded only)")
            elif k not in b:
                out.append(f"{path}.{k} (data.json only)")
            else:
                diff_keys(a[k], b[k], f"{path}.{k}", out, limit)
            if len(out) >= limit:
                return out
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append(f"{path} (len {len(a)} != {len(b)})")
            return out
        for i, (x, y) in enumerate(zip(a, b)):
            diff_keys(x, y, f"{path}[{i}]", out, limit)
            if len(out) >= limit:
                return out
    elif a != b:
        out.append(f"{path} ({a!r} != {b!r})")
    return out


def main(argv: list[str]) -> int:
    check = "--check" in argv
    html = HTML.read_text(encoding="utf-8")
    m = PATTERN.search(html)
    if not m:
        print("내장 JSON 블록을 찾지 못했습니다: " + str(HTML))
        return 2

    data = load(DATA)
    current_text = m.group(1)
    try:
        current = json.loads(current_text)
    except json.JSONDecodeError as exc:
        print(f"내장 JSON 이 깨져 있습니다: {exc}")
        current = None

    if check:
        if current is None:
            return 1
        diffs = diff_keys(current, data)
        if not diffs:
            print("일치: 내장 JSON == data.json")
            return 0
        print("불일치 " + str(len(diffs)) + "건 (embedded → data.json 기준)")
        for d in diffs:
            print("  - " + d)
        return 1

    if current is not None and not diff_keys(current, data):
        print("이미 일치: 변경 없음")
        return 0

    html = html[: m.start(1)] + dumps(data) + html[m.end(1) :]
    HTML.write_text(html, encoding="utf-8")
    print("동기화 완료: hub/index.html 내장 JSON ← hub/data.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
