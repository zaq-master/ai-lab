#!/usr/bin/env python3
"""孤立ページ点検：docs/ の全HTMLから各記事ページ（docs/posts/*.html）への内部リンクを数える。
分類：
  body    … 他記事の本文（自動の「あわせて読みたい」・セール帯を除く）から＝手で書いた文中リンク
  related … build.py が自動で付ける「あわせて読みたい」（各記事3本）
  banner  … 記事上部のセール帯（期間限定・全記事共通）
  index   … トップページ（カード一覧・特集/ツール枠）
  other   … about・apps など記事以外のページ
自ページへのリンクは数えない。同じページから同じ記事への複数リンクは1本と数える。
使い方：python3 ops/audit/orphan_links.py [--tsv]
"""
import re, sys, pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
POSTS = sorted(p.stem for p in (DOCS / "posts").glob("*.html"))
HREF = re.compile(r'href="([^"#?]+)')


def targets(chunk, src_dir):
    out = set()
    for h in HREF.findall(chunk):
        if h.startswith(("http", "//", "mailto:")):
            h = re.sub(r"^https://zaq-master\.github\.io/ai-lab/", "", h)
            if h.startswith("http"):
                continue
            p = (DOCS / h).resolve()
        else:
            p = (src_dir / h).resolve()
        if p.parent == (DOCS / "posts").resolve() and p.suffix == ".html":
            out.add(p.stem)
    return out


def main():
    cnt = {s: defaultdict(set) for s in POSTS}
    for f in sorted(DOCS.rglob("*.html")):
        rel = f.relative_to(DOCS).as_posix()
        if rel.startswith("sns/"):
            continue  # noindex のSNS素材
        s = f.read_text(encoding="utf-8")
        art = re.search(r"<article>(.*)</article>", s, re.S)
        if rel.startswith("posts/"):
            me = f.stem
            a = art.group(1) if art else ""
            rel_sec = "".join(re.findall(r'<section class="related">.*?</section>', a, re.S))
            bar = "".join(re.findall(r'<p class="sale-bar">.*?</p>', a, re.S))
            body = re.sub(r'<section class="related">.*?</section>', "", a, flags=re.S)
            body = re.sub(r'<p class="sale-bar">.*?</p>', "", body, flags=re.S)
            for kind, chunk in (("body", body), ("related", rel_sec), ("banner", bar)):
                for t in targets(chunk, f.parent) - {me}:
                    cnt[t][kind].add(me)
        elif rel == "index.html":
            for t in targets(s, f.parent):
                cnt[t]["index"].add("index")
        else:
            for t in targets(art.group(1) if art else s, f.parent):
                cnt[t]["other"].add(rel)
    rows = []
    for p in POSTS:
        c = cnt[p]
        rows.append((p, len(c["body"]), len(c["related"]), len(c["banner"]), len(c["index"]), len(c["other"]),
                     ",".join(sorted(c["body"]))))
    rows.sort(key=lambda r: (r[1], r[2], r[0]))
    if "--tsv" in sys.argv:
        print("slug\tbody\trelated\tbanner\tindex\tother\tbody_from")
        for r in rows:
            print("\t".join(map(str, r)))
        return
    print("| 記事 | 本文から | 自動関連 | セール帯 | トップ | その他 | 本文リンク元 |")
    print("|---|---:|---:|---:|---:|---:|---|")
    for r in rows:
        print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6] or '—'} |")
    print(f"\n記事数 {len(rows)}／本文被リンク0本 {sum(r[1]==0 for r in rows)}／1本 {sum(r[1]==1 for r in rows)}"
          f"／本文0かつ自動関連0（トップ等からのみ） {sum(r[1]==0 and r[2]==0 for r in rows)}")


if __name__ == "__main__":
    main()
