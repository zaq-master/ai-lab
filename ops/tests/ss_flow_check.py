#!/usr/bin/env python3
"""SS導線チェック（2026-12-02 12:06）：作業用コピーで時刻を固定してbuild→トップ・SS記事・買いまわり計算の題名／楽天ボタン数／計算ページ・メモへのリンク／PR／内部リンク切れを表示。
使い方: python3 ops/tests/ss_flow_check.py <作業用フォルダ> 2026-12-04T20:01 [...]  ※リポジトリは変えない"""
import sys, shutil, pathlib, datetime, re, runpy, io, contextlib
src = pathlib.Path(__file__).resolve().parents[2]; work = pathlib.Path(sys.argv[1])
pages = {"top":"index.html","ss":"posts/rakuten-supersale-fuyu-memo.html","calc":"posts/rakuten-supersale-point-calculator.html"}
for t in sys.argv[2:]:
    if work.exists(): shutil.rmtree(work)
    shutil.copytree(src, work, ignore=shutil.ignore_patterns(".git","media","music"))
    shutil.copytree(src/".git", work/".git")  # build uses git dates
    sys.path.insert(0, str(work)); import importlib
    if "build" in sys.modules: del sys.modules["build"]
    b = importlib.import_module("build")
    fixed = datetime.datetime.fromisoformat(t); b.jst_now = lambda: fixed
    with contextlib.redirect_stdout(io.StringIO()): b.main()
    sys.path.pop(0)
    print(f"=== {t}")
    allhtml = {p.relative_to(work/'docs').as_posix() for p in (work/'docs').rglob('*.html')}
    for k, rel in pages.items():
        h = (work/"docs"/rel).read_text()
        title = re.search(r"<title>(.*?)</title>", h).group(1)
        raku = len(re.findall(r'href="[^"]*(?:af\.moshimo\.com|rakuten)[^"]*"', h))
        aid = len(re.findall(r'a_id=5877487', h))
        calc = len(re.findall(r'href="[^"]*rakuten-supersale-point-calculator\.html', h))
        memo = len(re.findall(r'href="[^"]*rakuten-supersale-fuyu-memo\.html', h))
        pr = ("【PR】" in h) or ("広告" in h)
        # internal broken links
        base = pathlib.PurePosixPath(rel).parent
        broken = []
        for href in re.findall(r'href="([^"#?]+\.html)', h):
            if href.startswith("http"): continue
            p = pathlib.PurePosixPath(base, href)
            parts=[]
            for x in p.parts:
                if x=="..": parts.pop()
                elif x!=".": parts.append(x)
            if "/".join(parts) not in allhtml: broken.append(href)
        print(f"{k:4} title={title[:40]} | 楽天ボタン{raku}(a_id{aid}) 計算へ{calc} メモへ{memo} PR={pr} リンク切れ{len(broken)} {broken[:3]}")
