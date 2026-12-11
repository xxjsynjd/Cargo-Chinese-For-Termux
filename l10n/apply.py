"""把 cargo 源码中的 CLI 文案替换为中文（按字符串字面量精确匹配，保留转义）。"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from zh_part1 import D1  # noqa: E402
from zh_part2 import D2  # noqa: E402

EN2ZH = {**D1, **D2}
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/cargo-src/cargo-0.101.0/src/bin/cargo")

LIT = re.compile(
    r'//[^\n]*'
    r'|/\*.*?\*/'
    r'|r#*"(?:[^"]|"(?!#))*"#*'
    r'|b?"(?:[^"\\]|\\.)*"'
    r"|'(?:[^'\\]|\\.)'",
    re.S,
)


def unescape(s: str) -> str:
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            mapping = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\", "0": "\0", "'": "'"}
            out.append(mapping.get(n, "\\" + n))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def esc(t: str) -> str:
    return (
        t.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\t", "\\t")
        .replace("\r", "\\r")
    )


stats = {"files": 0, "replaced": 0, "missed": []}
seen = set()

for path in sorted(ROOT.rglob("*.rs")):
    src = path.read_text(encoding="utf-8")
    changed = False
    out = []
    pos = 0
    for m in LIT.finditer(src):
        raw = m.group(0)
        if raw.startswith("//") or raw.startswith("/*") or raw.startswith("'"):
            continue
        if raw.startswith('r'):
            continue
        if raw.startswith('b"'):
            raw = raw[1:]
        body = raw[1:-1]
        text = unescape(body)
        zh = EN2ZH.get(text)
        if zh is None:
            continue
        out.append(src[pos:m.start()])
        out.append('"' + esc(zh) + '"')
        pos = m.end()
        changed = True
        stats["replaced"] += 1
        seen.add(text)
    if changed:
        out.append(src[pos:])
        path.write_text("".join(out), encoding="utf-8")
        stats["files"] += 1

stats["missed"] = [k for k in EN2ZH if k not in seen]
print(json.dumps({"files": stats["files"], "replaced": stats["replaced"], "missed_count": len(stats["missed"])}, ensure_ascii=False))
for k in stats["missed"][:20]:
    print("未命中:", k[:90])
