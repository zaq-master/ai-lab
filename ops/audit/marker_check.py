"""公開待ちスクリプトの「目印の行」が今の記事にあるかを一括で照合する（2026-12-12 19:10 カンサ作成）

使い方（リポジトリ直下で）：python3 ops/audit/marker_check.py
  - 何も書きかえない（読むだけ）。終了コード：見つからない目印があれば1、なければ0
  - 対象：ops/drafts/publish_*.py（retired/ は除く）。すでに公開済み（content/posts/<slug>.md がある）のスクリプトは「公開済み」で飛ばす
  - 目印の取り出し元：EDITS（Dec型）・REPLACES（置き換え）・CFG["edits"]（jan/feb_publish_lib 型）。
    inline・cond は自分の下書きの中の話なので対象外
  - 判定：
      OK        … 目印が1か所だけある（行全体一致。目印が改行で終わるスクリプト＝ご飯 は部分一致で数える）
      後から    … 今は無いが、ほかの公開待ちスクリプトが足す文／公開する下書きの中にある、または相手の記事自体が公開待ち
      複数      … 2か所以上（スクリプトが止まるか飛ばす）
      見つからない … 上のどれでもない（直す必要あり）
"""
import importlib.util, pathlib, re, sys

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "ops/drafts"
P = ROOT / "content/posts"
sys.path.insert(0, str(D))


def load(path):
    spec = importlib.util.spec_from_file_location("mc_" + re.sub(r"\W", "_", path.stem), path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)  # __name__ が "__main__" でないので本番は動かない
    return m


def extract(m):
    """[(相手ファイル, 目印, 足す文 or None, 種類)] と slug・下書きパスを返す"""
    out, slug, src = [], None, None
    cfg = getattr(m, "CFG", None)
    if isinstance(cfg, dict):
        slug, src = cfg.get("slug"), cfg.get("src")
        for t in cfg.get("edits", []):
            out.append((t[0], t[1], t[3] if len(t) > 3 else None, "edits"))
    for t in getattr(m, "EDITS", []) or []:
        add = t[3] if len(t) >= 4 and t[2] in ("after", "before") else t[2]
        kind = "replace" if m.__name__.endswith("oosouji_2026_11_30") else "EDITS"
        out.append((t[0], t[1], add, kind))
    for t in getattr(m, "REPLACES", []) or []:
        out.append((t[0], t[1], t[2], "REPLACES"))
    slug = slug or getattr(m, "SLUG", None)
    if slug is None and getattr(m, "DST", None) is not None:  # SLUG を持たない作り（publish_oosouji）
        slug = pathlib.Path(m.DST).stem
    if src is None and getattr(m, "SRC", None) is not None:
        src = str(m.SRC)
    return out, slug, src


def count(text, anchor):
    if anchor.endswith("\n"):  # 部分一致で数える作り（publish_gohan）
        return text.count(anchor)
    return sum(1 for x in text.split("\n") if x == anchor)


def main():
    scripts = sorted(D.glob("publish_*.py"))
    info = {}
    for s in scripts:
        try:
            m = load(s)
        except SystemExit as e:
            info[s.name] = ("読めない", str(e), [], None, None)
            continue
        edits, slug, src = extract(m)
        published = bool(slug) and (P / f"{slug}.md").exists()
        info[s.name] = ("公開済み" if published else "公開待ち", "", edits, slug, src)

    pending = {k: v for k, v in info.items() if v[0] == "公開待ち"}
    pending_slugs = {v[3]: k for k, v in pending.items() if v[3]}
    # ほかの公開待ちが足す文・公開する下書きの本文（「後から現れる」かの判定用）
    later_texts = []
    for k, v in pending.items():
        for f, a, add, kind in v[2]:
            if add:
                later_texts.append((k, add))
        if v[4]:
            p = pathlib.Path(v[4])
            p = p if p.is_absolute() else ROOT / p
            if p.exists():
                later_texts.append((k, p.read_text(encoding="utf-8")))

    res = {"OK": [], "後から": [], "複数": [], "見つからない": []}
    for k, v in sorted(pending.items()):
        for f, a, add, kind in v[2]:
            fp = P / f
            short = a.strip()[:60]
            if not fp.exists():
                stem = f[:-3] if f.endswith(".md") else f
                if stem in pending_slugs:
                    o = pending_slugs[stem]
                    srcp = pathlib.Path(pending[o][4]) if pending[o][4] else None
                    srcp = srcp if (srcp is None or srcp.is_absolute()) else ROOT / srcp
                    nd = count(srcp.read_text(encoding="utf-8"), a) if srcp and srcp.exists() else -1
                    tag = f"相手の記事が公開待ち（{o}）・その下書きに目印{nd}か所"
                    (res["後から"] if nd == 1 else res["見つからない"]).append((k, f, short, tag))
                else:
                    res["見つからない"].append((k, f, short, "相手の記事ファイルが無い"))
                continue
            t = fp.read_text(encoding="utf-8")
            if add and f"]({v[3]}.html" in t and kind != "REPLACES":
                res["OK"].append((k, f, short, "もうリンク済み（スクリプトは飛ばす／止まる）"))
                continue
            n = count(t, a)
            if n == 1:
                res["OK"].append((k, f, short, ""))
            elif n > 1:
                res["複数"].append((k, f, short, f"{n}か所"))
            else:
                who = [o for o, txt in later_texts if o != k and a.strip() in txt]
                if who:
                    res["後から"].append((k, f, short, f"ほかの公開待ちが足す（{', '.join(sorted(set(who)))}）"))
                else:
                    res["見つからない"].append((k, f, short, "今の記事にも、ほかの公開待ちが足す文にも無い"))

    print(f"スクリプト {len(scripts)}本（公開待ち {len(pending)}・公開済み {sum(1 for v in info.values() if v[0]=='公開済み')}・"
          f"読めない {sum(1 for v in info.values() if v[0]=='読めない')}）")
    for k, v in info.items():
        if v[0] != "公開待ち":
            print(f"  [{v[0]}] {k} {v[1]}")
    for cat in ("OK", "後から", "複数", "見つからない"):
        print(f"\n## {cat}：{len(res[cat])}件")
        for k, f, short, note in res[cat]:
            print(f"- {k} → {f}：「{short}」 {note}")
    return 1 if (res["見つからない"] or res["複数"]) else 0


if __name__ == "__main__":
    sys.exit(main())
