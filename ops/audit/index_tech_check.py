#!/usr/bin/env python3
"""インデックス技術点検（読み取りのみ。docs/ を一切書き換えない）
Googleが載せない原因になりうる技術的な問題を docs/ の公開HTMLから機械的に洗い出す。
点検：canonical／noindex／title・description／本文の固有テキスト量と共通部分／
      sitemap と canonical の一致・lastmod 形式／robots.txt の Sitemap 行／
      Google所有確認ファイル・meta／内部リンク切れ（docs/ 内のファイル有無で判定）
使い方：python3 ops/audit/index_tech_check.py  （結果は標準出力）
"""
import re, html, json, pathlib, collections, datetime

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
BASE = "https://zaq-master.github.io/ai-lab/"


def expected_url(f):
    rel = f.relative_to(DOCS).as_posix()
    if rel == "index.html":
        return BASE
    if rel.endswith("/index.html"):
        return BASE + rel[: -len("index.html")]
    return BASE + rel


def attr(tag_re, s):
    m = re.search(tag_re, s, re.I | re.S)
    return html.unescape(m.group(1)).strip() if m else None


def visible_text(chunk):
    chunk = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", " ", chunk, flags=re.S | re.I)
    chunk = re.sub(r"<[^>]+>", " ", chunk)
    chunk = html.unescape(chunk)
    return re.sub(r"\s+", " ", chunk).strip()


def sentences(text):
    parts = re.split(r"[。！？!?\n]|\s{1,}", text)
    return [p.strip() for p in parts if len(p.strip()) >= 12]


def resolve_link(h, src):
    """docs/ 内の実ファイルを返す。外部なら None。"""
    h = h.split("#")[0].split("?")[0]
    if not h:
        return "SELF"
    if h.startswith(("mailto:", "tel:", "javascript:", "data:")):
        return None
    if h.startswith("//"):
        h = "https:" + h
    if h.startswith("http"):
        if not h.startswith(BASE.rstrip("/")):
            return None
        h = h[len(BASE.rstrip("/")):] or "/"
        p = DOCS / h.lstrip("/")
    elif h.startswith("/"):
        # ルート相対：github.io のルート（/ai-lab/ が付いていなければ別サイト扱い＝404の可能性）
        if h.startswith("/ai-lab/") or h == "/ai-lab":
            p = DOCS / h[len("/ai-lab/"):]
        else:
            return ("ROOTREL", h)
    else:
        p = (src.parent / h)
    p = pathlib.Path(str(p))
    return p


def exists(p):
    p = p.resolve()
    if p.is_dir():
        return (p / "index.html").exists()
    if p.exists():
        return True
    return False


def main():
    pages = sorted(DOCS.rglob("*.html"))
    rows = []
    problems = collections.defaultdict(list)
    titles = collections.defaultdict(list)
    descs = collections.defaultdict(list)
    bodies = {}

    for f in pages:
        rel = f.relative_to(DOCS).as_posix()
        s = f.read_text(encoding="utf-8", errors="replace")
        canon = attr(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', s) or \
            attr(r'<link[^>]+href=["\']([^"\']+)["\'][^>]*rel=["\']canonical', s)
        ncanon = len(re.findall(r'rel=["\']canonical', s, re.I))
        robots = attr(r'<meta[^>]+name=["\'](?:robots|googlebot)["\'][^>]*content=["\']([^"\']+)', s)
        title = attr(r"<title>(.*?)</title>", s)
        desc = attr(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', s)
        exp = expected_url(f)
        is_sns = rel.startswith("sns/")
        if not canon:
            problems["canonical_missing"].append(rel)
        elif canon != exp:
            problems["canonical_mismatch"].append(f"{rel} -> {canon}（期待 {exp}）")
        if ncanon > 1:
            problems["canonical_multi"].append(rel)
        if robots and "noindex" in robots.lower():
            problems["noindex"].append(f"{rel}: {robots}")
        if is_sns and not (robots and "noindex" in robots.lower()):
            problems["sns_no_noindex"].append(rel)
        if not title:
            problems["title_missing"].append(rel)
        else:
            titles[title].append(rel)
        if not desc:
            problems["desc_missing"].append(rel)
        else:
            descs[desc].append(rel)
        if re.search(r'google-site-verification', s):
            problems["gsv_meta_found"].append(rel)
        if not is_sns:
            if not re.search(r'<html[^>]+lang=["\']ja', s):
                problems["lang_missing"].append(rel)
            for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
                try:
                    json.loads(j)
                except Exception as e:
                    problems["jsonld_invalid"].append(f"{rel}: {e}")
            if re.search(r'http-equiv=["\']refresh', s, re.I):
                problems["meta_refresh"].append(rel)

        # 本文
        m = re.search(r"<article[^>]*>(.*?)</article>", s, re.S)
        main_html = m.group(1) if m else (re.search(r"<main[^>]*>(.*?)</main>", s, re.S) or re.search(r"<body[^>]*>(.*)</body>", s, re.S)).group(1)
        whole = visible_text(re.search(r"<body[^>]*>(.*)</body>", s, re.S).group(1)) if "<body" in s else visible_text(s)
        bodies[rel] = (visible_text(main_html), whole)

        # 内部リンク
        for h in re.findall(r'(?:href|src)=["\']([^"\']+)["\']', s):
            r = resolve_link(h, f)
            if r is None or r == "SELF":
                continue
            if isinstance(r, tuple):
                problems["rootrel_link"].append(f"{rel}: {r[1]}")
                continue
            if not exists(r):
                problems["broken_link"].append(f"{rel}: {h}")
            # ドメイン揺れ
        for h in re.findall(r'href=["\'](http://zaq-master[^"\']*|https://zaq-master\.github\.io/(?!ai-lab)[^"\']*)', s):
            problems["domain_variant"].append(f"{rel}: {h}")

        rows.append(dict(rel=rel, canon=canon, title=title, desc=desc, robots=robots,
                         tlen=len(title or ""), dlen=len(desc or "")))

    for t, v in titles.items():
        if len(v) > 1:
            problems["title_dup"].append(f"{t}: {v}")
    for d, v in descs.items():
        if len(v) > 1:
            problems["desc_dup"].append(f"{d[:40]}…: {v}")

    # 本文の固有テキスト量（記事のみ）：全記事の半数以上に出る「文」をテンプレとみなす
    post_keys = [k for k in bodies if k.startswith("posts/")]
    sent_freq = collections.Counter()
    whole_freq = collections.Counter()
    for k in post_keys:
        sent_freq.update(set(sentences(bodies[k][0])))
        whole_freq.update(set(sentences(bodies[k][1])))
    th = max(2, len(post_keys) // 4)  # 25%以上の記事に出る文＝共通文
    uniq_rows = []
    for k in post_keys:
        art, whole = bodies[k]
        ss = sentences(art)
        common_chars = sum(len(x) for x in ss if sent_freq[x] >= th)
        art_chars = len(art.replace(" ", ""))
        ws = sentences(whole)
        w_common = sum(len(x) for x in ws if whole_freq[x] >= th)
        w_chars = len(whole.replace(" ", ""))
        uniq_rows.append((art_chars - common_chars, art_chars, common_chars, w_chars, w_common, k))
    uniq_rows.sort()

    # 記事同士の近似重複（文単位 Jaccard）
    sets = {k: set(x for x in sentences(bodies[k][0]) if sent_freq[x] < th) for k in post_keys}
    near = []
    for i, a in enumerate(post_keys):
        for b in post_keys[i + 1:]:
            A, B = sets[a], sets[b]
            if A and B:
                j = len(A & B) / len(A | B)
                if j >= 0.2:
                    near.append((round(j, 2), a, b))
    near.sort(reverse=True)

    # sitemap
    sm = (DOCS / "sitemap.xml").read_text(encoding="utf-8")
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", sm)
    canon_set = {r["canon"] for r in rows if r["canon"]}
    sm_not_canon = [u for u in locs if u not in canon_set]
    canon_not_sm = sorted(r["rel"] for r in rows if r["canon"] and r["canon"] not in locs and not r["rel"].startswith("sns/"))
    bad_lastmod = [x for x in lastmods if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T[\d:]+(Z|[+-]\d{2}:\d{2}))?", x)]
    future_lastmod = [x for x in lastmods if x[:10] > datetime.date.today().isoformat()]
    dup_locs = [u for u, c in collections.Counter(locs).items() if c > 1]
    sm_missing_file = []
    for u in locs:
        p = DOCS / u[len(BASE):] if u.startswith(BASE) else None
        if p is None or not exists(p):
            sm_missing_file.append(u)
    robots_txt = (DOCS / "robots.txt").read_text(encoding="utf-8")
    gfiles = [p.name for p in DOCS.glob("google*.html")]

    # 出力
    print("# pages", len(pages), "posts", len(post_keys))
    print("# sitemap locs", len(locs), "lastmod", len(lastmods), "dup", dup_locs)
    print("sitemap_not_canonical", sm_not_canon)
    print("canonical_not_in_sitemap(非sns)", canon_not_sm)
    print("sitemap_missing_file", sm_missing_file)
    print("bad_lastmod", bad_lastmod, "future_lastmod", future_lastmod)
    print("robots.txt:", robots_txt.replace("\n", " | "))
    print("google*.html:", gfiles)
    for k in sorted(problems):
        v = problems[k]
        print(f"\n## {k} ({len(v)})")
        for x in v[:60]:
            print("  ", x)
    print("\n## title/desc 長さ（記事）")
    for r in rows:
        if r["rel"].startswith("posts/") or r["rel"] in ("index.html", "about.html", "apps/sub-check/index.html"):
            flag = []
            if r["tlen"] > 60: flag.append("title長")
            if r["dlen"] < 50: flag.append("desc短")
            if r["dlen"] > 160: flag.append("desc長")
            print(f"  {r['tlen']:3d} {r['dlen']:3d} {r['rel']} {' '.join(flag)}")
    print("\n## 本文の固有文字数（少ない順）：固有 / 記事本文 / 本文中の共通文 / ページ全体 / ページ全体の共通文")
    for u, a, c, w, wc, k in uniq_rows:
        print(f"  {u:6d} {a:6d} {c:5d} {w:6d} {wc:5d} ({wc*100//max(w,1)}%) {k}")
    print("\n## 記事同士の近似重複（固有文のJaccard>=0.2）")
    for x in near:
        print("  ", x)


if __name__ == "__main__":
    main()
