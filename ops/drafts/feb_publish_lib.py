"""2月向けの下書き3本（恵方巻の炊飯・バレンタインの手作りお菓子・布団クリーナー）の公開スクリプトの共通部分
（2026-12-10 ペンネ作成）。これだけを実行しても何もしない。
各記事のスクリプト ops/drafts/publish_<記事名>_feb.py から呼ばれる。
中身は 1月の共通部分 ops/drafts/jan_publish_lib.py をそのまま使い（止まる条件・書き込み・元に戻す処理は同じ）、
次の2つだけを2月用に差し替える：
  1. 受け付ける公開日の範囲を記事ごとに決める（1月は全記事 2027-01-01〜01-31 だった）
     例：恵方巻は節分（2/3）を過ぎたら出さない、バレンタインは 2/13 まで
  2. 本文の途中にある「条件つきの1文」のコメント（INLINE）を処理する
     リンク先の記事が content/posts にあればコメントを本文の1文に置きかえ、無ければコメントごと消す
     （1月の共通部分は products 以外のコメントが残ると止めるので、その前に片づける）
  3. （2026-12-10 追加・新生活／電動アシストの2本だけが使う）本文にコメントを置かない「条件つきの1行」（COND）
     リンク先の記事が content/posts にあれば本文の決まった行の直後・関連記事に1行足し、無ければ何もしない
手順書：ops/drafts/publish_steps_2027-02_feb3.md
"""
import datetime, pathlib, re, sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jan_publish_lib as base  # noqa: E402

P = base.P


def _check_args(example):
    a = sys.argv[1:]
    if a.count("--date") > 1:
        sys.exit("止めた：--date が2回ある（1回だけ書く）")
    skip = a.index("--date") + 1 if "--date" in a else -1
    bad = [x for i, x in enumerate(a) if i != skip and x not in ("--date", "--check", "--allow-early")]
    if bad:
        sys.exit(f"止めた：知らない引数 {bad}（使えるのは --date {example}・--check・--allow-early だけ。打ち間違いで本番にならないよう止めた）")


def _publish_date(first, last, why):
    _check_args(first)
    if "--date" not in sys.argv:
        sys.exit(f"止めた：公開日を --date {first} の形で必ず指定する（公開日は計画回が決める。この記事は {first}〜{last}）")
    i = sys.argv.index("--date")
    try:
        d = datetime.date.fromisoformat(sys.argv[i + 1])
    except (IndexError, ValueError):
        sys.exit(f"止めた：--date は {first} の形で書く")
    if not (first <= d <= last):
        sys.exit(f"止めた：--date {d} は受け付けない。{first}〜{last} の日付だけ（{why}）")
    return d


def _inline_fix(text, inline):
    """inline：[(コメントの書き出し, リンク先の記事名, 置きかえる1文 or None, 関連記事に足す1行 or None)]"""
    for head, slug, sentence, related in inline:
        m = re.search(r"<!--\s*" + re.escape(head) + r".*?-->\n?", text, flags=re.S)
        if not m:
            continue  # もう片づいている（下書きを手で直した後など）
        exists = (P / f"{slug}.md").exists()
        text = text[:m.start()] + ((sentence + "\n") if exists and sentence else "") + text[m.end():]
        if exists and related and related not in text:
            lines = text.split("\n")
            try:
                h = lines.index("## 関連記事")
            except ValueError:
                sys.exit("止めた：本文に「## 関連記事」の見出しが無い（条件つきの1行を足せない）")
            j = h + 1
            while j < len(lines) and lines[j].startswith("- "):
                j += 1
            lines[j:j] = [related]
            text = "\n".join(lines)
        print(f"条件つきの文：{slug} は {'ある → 本文に1文' + ('と関連記事に1行' if related else '') + 'を入れる' if exists else 'まだ無い → コメントごと消す'}")
    return text


def _add_related(text, related):
    lines = text.split("\n")
    try:
        h = lines.index("## 関連記事")
    except ValueError:
        sys.exit("止めた：本文に「## 関連記事」の見出しが無い（条件つきの1行を足せない）")
    j = h + 1
    while j < len(lines) and lines[j].startswith("- "):
        j += 1
    lines[j:j] = [related]
    return "\n".join(lines)


def _cond_fix(text, cond):
    """コメントを置かずに、相手の記事があるときだけ足す（2026-12-10 新生活・電動アシスト用に追加。既存3本は使わない）
    cond：[(リンク先の記事名, 本文の位置の行 or None, その直後に足す1行 or None, 関連記事に足す1行 or None)]
    相手の記事が content/posts に無ければ何も足さない（本文にコメントもTODOも残らない）"""
    for slug, anchor, sentence, related in cond:
        if not (P / f"{slug}.md").exists():
            print(f"条件つきの文：{slug} はまだ無い → 足さない")
            continue
        if f"]({slug}.html" in text:
            print(f"条件つきの文：{slug} はもう本文にリンクあり → 足さない")
            continue
        if anchor and sentence:
            lines = text.split("\n")
            idx = [i for i, x in enumerate(lines) if x == anchor]
            if len(idx) != 1:
                sys.exit(f"止めた：条件つきの文を足す位置の行が本文に1つだけ見つからない（{len(idx)}個）：{anchor[:40]}")
            lines[idx[0] + 1:idx[0] + 1] = [sentence]
            text = "\n".join(lines)
        if related:
            text = _add_related(text, related)
        print(f"条件つきの文：{slug} は ある → " + "と".join(x for x, y in (("本文に1行", anchor and sentence), ("関連記事に1行", related)) if y) + "を入れる")
    return text


def run(c, first, last, why):
    """c は jan_publish_lib.run と同じ形（slug, src, key, kw, label, edits）に inline・cond を足したもの"""
    base.publish_date = lambda latest=None: _publish_date(first, last, why)
    inline = c.get("inline")
    if inline:
        orig_strip = base.strip_memos
        base.strip_memos = lambda s: _inline_fix(orig_strip(s), inline)
    cond = c.get("cond")
    if cond:
        orig_strip2 = base.strip_memos
        base.strip_memos = lambda s: _cond_fix(orig_strip2(s), cond)
    base.run(c)
