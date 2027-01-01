"""1月公開の下書き5本（凍結防止ヒーター・受験生の勉強部屋・ノンフライヤー・靴乾燥機・カーボン／ハロゲン）の
公開スクリプトの共通部分（2026-12-09 ペンネ作成）。これだけを実行しても何もしない。
各記事のスクリプト ops/drafts/publish_<記事名>_jan.py から呼ばれる。作りは publish_nenga_2026-12-10.py と同じ。
手順書：ops/drafts/publish_steps_2027-01_jan5.md

止まる条件（止まったら何も書きかえない）：
  - --date が無い／形がおかしい／2027-01-01〜2027-01-31 の外（記事ごとにもっと早い締切があればそれも）
  - 日本時間の今日が公開日より前（試しのときだけ --allow-early）
  - 日本時間の今日が公開日より後（過去の日付で出さない。2026-12-09 カンサ追加）
  - 知らない引数がある（--chek などの打ち間違いを本番扱いにしない。2026-12-09 カンサ追加）
  - 記事がもう content/posts にある（二重実行）
  - 下書きに「要判断」の文字がどこかに残っている（メモの中でも止める。決めたら注記ごと消す）
  - 先頭・末尾のメモを消したあとの本文に、TODO・要確認などの文字や、products 以外のコメントが残っている
  - front matter の date の行が1つでない
  - 【PR】・「おすすめの探し方（PR）」・pr-osusume の目印・「AI（電脳アリス）が」・「実機で測った記録ではありません」が無い
  - 本文に楽天・もしもの直書きURLがある
  - 文中リンク先の記事（#の付いたリンクはその目印も）が content/posts に無い
  - 商品枠が KEYWORDS に別のキーワードで登録済み（勝手に上書きしない）
  - make_links 実行後にその商品枠のリンクが入っていない（このときは全部元に戻す）
逆リンク（ほかの記事からこの記事へのリンク1か所）は、位置の行が見つからないときは止めずに飛ばし、手で足す文を表示する。
"""
import datetime, json, pathlib, re, subprocess, sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "content/posts"
MK = ROOT / "ops/make_links.py"
PJ = ROOT / "content/products.json"
FIRST, LAST = datetime.date(2027, 1, 1), datetime.date(2027, 1, 31)
# 本文（メモを消した後）に残っていたら止める文字
HOLD_WORDS = ("要判断", "TODO", "ToDo", "todo", "要確認", "FIXME", "XXX", "仮置き", "未確定", "【メモ】", "★")
MEMO_WORDS = ("下書きメモ", "ペンネ", "カンサ", "content/posts", "ops/", "check_affiliate", "make_links", "products.json", "未登録", "出典一覧", "検算")
NEED = ("【PR】", "おすすめの探し方（PR）", '<div id="pr-osusume"></div>', "AI（電脳アリス）が", "実機で測った記録ではありません")
OLD_CHECKED = re.compile(r"2026年1[12]月確認|2026-1[12]-\d\d確認")  # 11月も含める（窓用ヒーターの「2026-11-04確認」を見落とさない。注意の表示だけで止めない。2026-12-11 19:30 ペンネ）


def jst_today():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()


def check_args():
    """知らない引数があれば止める（2026-12-09 カンサ追加：--check の打ち間違い（--chek 等）が本番扱いになるのを防ぐ）"""
    a = sys.argv[1:]
    if a.count("--date") > 1:
        sys.exit("止めた：--date が2回ある（1回だけ書く）")
    skip = a.index("--date") + 1 if "--date" in a else -1
    bad = [x for i, x in enumerate(a) if i != skip and x not in ("--date", "--check", "--allow-early")]
    if bad:
        sys.exit(f"止めた：知らない引数 {bad}（使えるのは --date 2027-01-05・--check・--allow-early だけ。打ち間違いで本番にならないよう止めた）")


def publish_date(latest=None):
    check_args()
    last = min(LAST, latest) if latest else LAST
    if "--date" not in sys.argv:
        sys.exit(f"止めた：公開日を --date {FIRST} の形で必ず指定する（1月の公開日は計画回が決める。{FIRST}〜{last}）")
    i = sys.argv.index("--date")
    try:
        d = datetime.date.fromisoformat(sys.argv[i + 1])
    except (IndexError, ValueError):
        sys.exit("止めた：--date は 2027-01-05 の形で書く")
    if not (FIRST <= d <= last):
        why = "" if last == LAST else f"（この記事は {last} より後に出すと内容が古くなるため）"
        sys.exit(f"止めた：--date {d} は受け付けない。{FIRST}〜{last} の日付だけ{why}")
    return d


def strip_memos(s):
    """先頭のメモ（<!-- … -->）と末尾のメモを消す。products の目印は残す"""
    s = s.lstrip("﻿")
    if s.startswith("<!--"):
        s = s[s.index("-->") + 3:]
    s = s.lstrip("\n").rstrip()
    i = s.rfind("\n<!--")
    if i != -1 and s.endswith("-->") and not re.fullmatch(r"<!--\s*products:.*?-->", s[i + 1:].strip()):
        s = s[:i]
    return re.sub(r"\n{3,}", "\n\n", s).rstrip("\n") + "\n"


def insert(text, anchor, where, add):
    lines = text.split("\n")
    idx = [i for i, x in enumerate(lines) if x == anchor]
    if len(idx) != 1:
        return None
    at = idx[0] + 1 if where == "after" else idx[0]
    lines[at:at] = add.split("\n")
    return "\n".join(lines)


def add_keyword(mk, key, kw):
    """KEYWORDS の閉じ括弧の直前に1行足した make_links.py の文字列を返す（もう同じ行があれば None）"""
    m = re.search(rf'^\s*"{re.escape(key)}"\s*:\s*"(.*?)"', mk, flags=re.M)
    if m:
        if m.group(1) != kw:
            sys.exit(f"止めた：KEYWORDS に {key} が別のキーワード「{m.group(1)}」で登録済み（上書きしない。手で確認）")
        return None
    lines = mk.split("\n")
    try:
        start = lines.index("KEYWORDS = {")
        end = lines.index("}", start)
    except ValueError:
        sys.exit("止めた：make_links.py の KEYWORDS = { … } の形が見つからない（手で1行足す）")
    lines[end:end] = [f'    "{key}": "{kw}",']
    return "\n".join(lines)


def run(c, latest=None):
    """c：slug, src, key, kw, label, edits=[(ファイル, 位置の行, "after"/"before", 足す文字列)]"""
    slug, key, kw = c["slug"], c["key"], c["kw"]
    src, dst = ROOT / c["src"], P / f"{slug}.md"
    products = f"<!-- products: {key} -->"
    check_only = "--check" in sys.argv
    pd = publish_date(latest)
    if jst_today() < pd and "--allow-early" not in sys.argv and not check_only:
        sys.exit(f"止めた：今日（日本時間 {jst_today()}）は公開日 {pd} より前です（試しのときだけ --allow-early）")
    # 2026-12-09 カンサ追加：公開日を過ぎてからの実行は止める（過去の日付で出す＝受験生の 1/15 締切をすり抜けるのを防ぐ）
    if jst_today() > pd and "--allow-early" not in sys.argv and not check_only:
        sys.exit(f"止めた：公開日 {pd} を過ぎている（日本時間の今日 {jst_today()}）。過去の日付では出さない。"
                 f"今日の日付で --date を指定し直す（締切を過ぎた記事は計画回に相談）")
    if dst.exists():
        sys.exit(f"止めた：記事はもう content/posts にあります（二重実行）：{dst.name}")
    if not src.exists():
        sys.exit(f"止めた：下書き {c['src']} が無い")
    raw = src.read_text(encoding="utf-8")
    if "要判断" in raw:
        n = [i + 1 for i, x in enumerate(raw.split("\n")) if "要判断" in x]
        sys.exit(f"止めた：下書きに「要判断」の注記が残っている（{n[:5]}行目）。決めたら注記ごと消してから実行")
    s = strip_memos(raw)
    if not s.startswith("---\n"):
        sys.exit("止めた：メモを消したあと、ファイルの先頭が front matter の --- になっていない")
    fm_end = s.index("\n---\n", 4)
    fm = s[:fm_end]
    if len(re.findall(r"^date: \d{4}-\d{2}-\d{2}$", fm, flags=re.M)) != 1:
        sys.exit("止めた：下書きの front matter に date の行が1つではない")
    s = re.sub(r"^date: \d{4}-\d{2}-\d{2}$", f"date: {pd}", fm, count=1, flags=re.M) + s[fm_end:]
    comments = re.findall(r"<!--.*?-->", s, flags=re.S)
    if comments != [products]:
        other = [x[:40].replace("\n", " ") for x in comments if x != products]
        sys.exit(f"止めた：本文に残るコメントが想定外（products の1個だけのはず）：{other or comments}")
    hold = [w for w in HOLD_WORDS if w in s]
    if hold:
        sys.exit(f"止めた：本文に要判断・TODO などのメモの文字が残っている：{hold}")
    left = [w for w in MEMO_WORDS if w in s]
    if left:
        sys.exit(f"止めた：メモの文字が本文に残っている：{left}")
    for need in NEED:
        if need not in s:
            sys.exit(f"止めた：記事に「{need}」が見つからない（PR表記・AI作成・実機レビューでない旨の明記）")
    if re.search(r"https?://[^\s\"\)]*(moshimo|hb\.afl\.rakuten|item\.rakuten|search\.rakuten)", s):
        sys.exit("止めた：本文に楽天・もしもの直書きURLがある")
    bad = []
    for target, frag in sorted(set(re.findall(r"\]\(([a-z0-9-]+)\.html(?:#([A-Za-z0-9_-]+))?\)", s))):
        f = P / f"{target}.md"
        if not f.exists():
            bad.append(f"{target}.html")
        elif frag and f'id="{frag}"' not in f.read_text(encoding="utf-8"):
            bad.append(f"{target}.html#{frag}")
    if bad:
        sys.exit(f"止めた：文中リンク先が無い {bad}")
    mk = MK.read_text(encoding="utf-8")
    pj_text = PJ.read_text(encoding="utf-8")
    prods = json.loads(pj_text)
    new_mk = add_keyword(mk, key, kw)
    need_pj = key not in prods
    # 逆リンク（先に全部確かめる。位置が無ければ飛ばして表示）
    new, skipped = {}, []
    for f, anchor, where, add in c.get("edits", []):
        if not (P / f).exists():
            skipped.append(f"{f}（記事が無い）")
            continue
        t = (P / f).read_text(encoding="utf-8")
        if f"]({slug}.html" in t:
            skipped.append(f"{f}（もうリンク済み）")
            continue
        r = insert(t, anchor, where, add)
        if r is None:
            skipped.append(f"{f}（位置の行が見つからない。手で足す文：{add.strip()}）")
            continue
        new[f] = r
    # 2027-01-01 10:40 ペンネ：古い確認日は最初の1つだけでなく全部（種類ごとの件数つき）を表示する（10:10カンサ監査 注意3）
    found = OLD_CHECKED.findall(s)
    old = "・".join(f"「{x}」{found.count(x)}か所" for x in dict.fromkeys(found))
    old_msg = f"\n注意：本文の確認日が古いまま：{old}（公開日に出典を開き直せたものだけ、その日付に直してから commit。開けなかった出典は書き換えない）" if old else ""
    if check_only:
        print(f"確認OK（何も書きかえていない）：{dst.name}・date {pd}・商品枠 {key}（KEYWORDS{'に追加予定' if new_mk else 'は登録済み'}・"
              f"products.json{'に追加予定' if need_pj else 'は登録済み'}）・逆リンク{len(new)}か所 {list(new)}"
              + (f"\n注意：逆リンクを飛ばす予定：{skipped}" if skipped else "") + old_msg)
        return
    orig = {f: (P / f).read_text(encoding="utf-8") for f in new}
    try:
        if new_mk is not None:
            MK.write_text(new_mk, encoding="utf-8")
        if need_pj:
            prods[key] = {"label": c["label"], "html": ""}
            PJ.write_text(json.dumps(prods, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out = subprocess.run([sys.executable, str(MK)], cwd=ROOT, capture_output=True, text=True)
        if out.returncode != 0:
            raise RuntimeError(f"make_links.py が失敗：{out.stderr.strip()[-300:]}")
        h = (json.loads(PJ.read_text(encoding="utf-8")).get(key) or {}).get("html", "")
        if "af.moshimo.com" not in h or "a_id=5877487" not in h or f"search/mall/{kw}/" not in unquote(unquote(h)):
            raise RuntimeError(f"make_links 実行後も {key} に正しいリンクが入っていない")
        for f, t in new.items():
            (P / f).write_text(t, encoding="utf-8")
        dst.write_text(s, encoding="utf-8")
    except BaseException as e:
        MK.write_text(mk, encoding="utf-8")
        PJ.write_text(pj_text, encoding="utf-8")
        for f, t in orig.items():
            (P / f).write_text(t, encoding="utf-8")
        dst.unlink(missing_ok=True)
        sys.exit(f"止めた：書き込み中にエラー（make_links.py・products.json・記事を元に戻しました）：{e}")
    msg = (f"OK：記事1本（{dst.name}・date {pd}）＋商品枠 {key}（KEYWORDS{'追加' if new_mk else 'は登録済み'}・products.json"
           f"{'追加' if need_pj else 'は登録済み'}・make_links：{out.stdout.strip()}）"
           f"＋逆リンク{len(new)}か所（{'・'.join(new) or 'なし'}）。下書き（ops/drafts）は残しています")
    if skipped:
        msg += f"\n注意：逆リンクを飛ばしました：{skipped}"
    msg += old_msg
    print(msg)
