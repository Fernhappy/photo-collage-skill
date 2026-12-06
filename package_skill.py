#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""照片拼图 Skill 发布前校验 + 打包。

运行：python scripts/package_skill.py
产物：工作区 photo-collage-release/photo-collage-skill-v1.0.0.zip
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VERSION = "1.0.0"
ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = Path(r"C:\Users\Administrator\WorkBuddy\2026-11-17-19-26-42")
OUT_DIR = WORKSPACE / "photo-collage-release"
OUT_ZIP = OUT_DIR / f"photo-collage-skill-v{VERSION}.zip"

REQUIRED = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "测试清单.md",
    "assets/collage.html",
    "scripts/package_skill.py",
]

errors: list[str] = []
warnings: list[str] = []


def check(cond: bool, msg: str) -> None:
    if cond:
        print(f"  [OK]   {msg}")
    else:
        errors.append(msg)
        print(f"  [FAIL] {msg}")


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def main() -> int:
    print(f"技能目录: {ROOT}")
    print("\n== 1. 必需文件 ==")
    for rel in REQUIRED:
        check((ROOT / rel).is_file(), f"存在 {rel}")

    if errors:
        print("\n缺少必需文件，先补齐再打包。")
        return 1

    skill_md = read("SKILL.md")
    html = read("assets/collage.html")

    print("\n== 2. SKILL.md 元数据 ==")
    check(skill_md.startswith("---\n"), "YAML frontmatter 起始")
    check(bool(re.search(r"^name:\s*\S+", skill_md, re.M)), "frontmatter 含 name")
    check(bool(re.search(r"^description:\s*\S+", skill_md, re.M)), "frontmatter 含 description")

    print("\n== 3. 隐私与外链检查 ==")
    external = re.findall(r"https?://[^\s\"'`<>]+", html)
    check(not external, f"collage.html 无外部 URL（发现 {len(external)} 个）")
    check("Content-Security-Policy" in html, "collage.html 含 CSP 硬约束")
    for api in ("XMLHttpRequest", "sendBeacon", "WebSocket", "EventSource", "localStorage", "indexedDB", "document.cookie"):
        check(api not in html, f"无 {api}")

    print("\n== 4. HTML 结构 ==")
    ids = re.findall(r"\bid=\"([^\"]+)\"", html)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    check(not dup, f"无重复 id（重复项: {dup}）")
    div_open = len(re.findall(r"<div\b", html))
    div_close = html.count("</div>")
    check(div_open == div_close, f"div 成对 ({div_open}/{div_close})")
    scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S | re.I)
    check(bool(scripts), f"找到 {len(scripts)} 段内联脚本")

    print("\n== 5. JS 语法 ==")
    node = shutil.which("node")
    if not node:
        warnings.append("未找到 node，跳过 JS 语法检查")
        print("  [WARN] 未找到 node，跳过 JS 语法检查")
    else:
        js = "\n;\n".join(scripts)
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as f:
            f.write(js)
            tmp = Path(f.name)
        try:
            r = subprocess.run([node, "--check", str(tmp)], capture_output=True, text=True)
            check(r.returncode == 0, "node --check 通过")
            if r.returncode != 0:
                print(r.stderr[:1200])
        finally:
            tmp.unlink(missing_ok=True)

    if errors:
        print(f"\n校验失败 {len(errors)} 项，未生成 zip。")
        return 1

    print("\n== 6. 打包 ==")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    import zipfile

    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in REQUIRED:
            z.write(ROOT / rel, arcname=f"photo-collage-skill/{rel}")

    with zipfile.ZipFile(OUT_ZIP) as z:
        names = z.namelist()
    check(len(names) == len(REQUIRED), f"zip 内文件数 {len(names)}/{len(REQUIRED)}")
    for n in names:
        print(f"    {n}")

    print(f"\n完成：{OUT_ZIP}")
    print(f"大小：{OUT_ZIP.stat().st_size:,} 字节")
    if warnings:
        print("提示：" + "；".join(warnings))
    return 0


if __name__ == "__main__":
    sys.exit(main())
