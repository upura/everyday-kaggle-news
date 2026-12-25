#!/usr/bin/env python3
"""docs/ 配下の全 Markdown からリンク・概念解説索引 docs/search.json を生成する。

GitHub Pages のビルドワークフローが Jekyll ビルド前に実行する。
各エントリ:
  t=タイトル, u=遷移先URL（概念解説は相対HTMLパス）, a=注釈・本文要約,
  p=掲載ページ（docs/ からの相対 HTML パス）, pt=ページ名, s=セクション名,
  k=種別（concept / solution / other）
"""
import json
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
DOCS = os.path.join(ROOT, "docs")

TITLE_PAT = r"(?:[^\[\]]|\[[^\[\]]*\])+"
URL_PAT = r"https?://(?:[^()\s]|\([^()\s]*\))+"

LINK_RE = re.compile(rf"^\s*-\s+\[({TITLE_PAT})\]\(({URL_PAT})\)(?::\s*(.+))?")
TABLE_ROW_RE = re.compile(rf"^\|\s*\[({TITLE_PAT})\]\(({URL_PAT})\)\s*\|(.*)$")
HEADING_RE = re.compile(r"^(#{1,3})\s+(.+)")
H3_HTML_RE = re.compile(r"<h3>(?:<a [^>]*>)?([^<]+)(?:</a>)?</h3>")
INLINE_LINK_RE = re.compile(rf"\[({TITLE_PAT})\]\((?:[^()\s]|\([^()\s]*\))+\)")


def strip_md(text):
    text = INLINE_LINK_RE.sub(r"\1", text)
    return text.replace("`", "").strip()


def kind_of(rel_md):
    if rel_md.startswith("wiki/concepts/"):
        return "concept"
    if rel_md == "solutions.md":
        return "solution"
    return "other"


entries = []
for dirpath, _, files in sorted(os.walk(DOCS)):
    for fname in sorted(files):
        if not fname.endswith(".md"):
            continue
        path = os.path.join(dirpath, fname)
        rel_md = os.path.relpath(path, DOCS).replace(os.sep, "/")
        if rel_md == "wiki/log.md":
            continue
        rel_html = rel_md[:-3] + ".html"
        kind = kind_of(rel_md)
        lines = open(path, encoding="utf-8").readlines()

        page_title = ""
        section = ""

        # 概念ページは「概要・押さえどころ」自体も 1 エントリとして索引化する
        if kind == "concept":
            overview_parts = []
            in_synthesis = False
            for raw in lines:
                hm = HEADING_RE.match(raw)
                if hm:
                    level, title = hm.group(1), hm.group(2).strip()
                    if level == "#" and not page_title:
                        page_title = title
                        in_synthesis = True
                        continue
                    if title == "押さえどころ":
                        in_synthesis = True
                        continue
                    if title in ("資料", "関連概念"):
                        break
                elif in_synthesis:
                    cleaned = strip_md(re.sub(r"^\s*-\s+", "", raw))
                    if cleaned:
                        overview_parts.append(cleaned)
            if page_title and overview_parts:
                entries.append({
                    "t": page_title,
                    "u": rel_html,
                    "a": " ".join(overview_parts),
                    "p": rel_html,
                    "pt": page_title,
                    "s": "概要・押さえどころ",
                    "k": "concept",
                })

        section = ""
        for line in lines:
            m = HEADING_RE.match(line)
            if m:
                if m.group(1) == "#" and not page_title:
                    page_title = m.group(2).strip()
                elif m.group(1) != "#":
                    section = m.group(2).strip()
                continue
            m = H3_HTML_RE.search(line)
            if m:
                section = m.group(1).strip()
                continue
            m = LINK_RE.match(line)
            if m:
                # 概念ページの「押さえどころ」内の引用リンクは「資料」と重複するためスキップ
                if kind == "concept" and section == "押さえどころ":
                    continue
                entries.append({
                    "t": m.group(1).strip(),
                    "u": m.group(2),
                    "a": strip_md(m.group(3)) if m.group(3) else "",
                    "p": rel_html,
                    "pt": page_title,
                    "s": section,
                    "k": kind,
                })
                continue
            m = TABLE_ROW_RE.match(line)
            if m:
                cols = [
                    strip_md(c)
                    for c in m.group(3).split("|")
                    if strip_md(c) and strip_md(c) != "-"
                ]
                entries.append({
                    "t": m.group(1).strip(),
                    "u": m.group(2),
                    "a": " / ".join(cols),
                    "p": rel_html,
                    "pt": page_title,
                    "s": section,
                    "k": kind,
                })

out = os.path.join(DOCS, "search.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(entries, f, ensure_ascii=False, separators=(",", ":"))
print(f"search.json: {len(entries)} entries")
