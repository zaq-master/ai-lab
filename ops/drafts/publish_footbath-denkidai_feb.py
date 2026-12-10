"""寒さのピーク向け：フットバス（足湯器）の電気代 記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補は手順書 ops/drafts/publish_steps_2027-02_feb3.md の「追加2本」）ので --date が必須。
2027-01-20〜2027-02-28 だけ受け付ける（本文の支援の段落が「1月・2月使用分」「1月・2月に使う分」で書かれているため2月中に出す）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_footbath-denkidai_feb.py --date 2027-01-20 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_footbath-denkidai_feb.py --date 2027-01-20           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_footbath-denkidai_draft.md → content/posts/footbath-denkidai.md
  （下書き先頭＝front matter の前のHTMLメモと末尾のメモを消し、date を公開日に）、
  商品枠 foot-bath「フットバス 足湯 保温」（既存の foot-warmer＝足温器 とは別枠。KEYWORDS に無いのでこのスクリプトが1行足す。
  products.json に枠を足して make_links を実行）、
  逆リンク1か所：足元暖房の記事（foot-heater-electricity-cost）の「## 器具タイプ別の考え方」の最後の段落
  「足元だけでなく下半身全体を温めたい人は…」の直後に空行＋1段落
  （リンク追加だけなので相手の記事の updated は変えない。1月の受験生スクリプトがこの記事に足すのは末尾近くの
   「冬の電気代・寒さ対策の記事とツールは…」の段落の直後で、別の行。12月・2月・新2本のスクリプトはこの記事を触らない）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "footbath-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 20), datetime.date(2027, 2, 28))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "寒さのピーク向け。本文の支援の段落が1月・2月使用分で書かれているため2月中だけ"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_footbath-denkidai_draft.md",
    key="foot-bath", kw="フットバス 足湯 保温", label="フットバス（足湯器）",
    edits=[
        ("foot-heater-electricity-cost.md",
         "足元だけでなく下半身全体を温めたい人は、[電気毛布・こたつの電気代（1時間の早見表）](denki-moufu-kotatsu-denkidai-telework.html)もあわせて比べてみてください。",
         "after",
         "\n足湯器（フットバス）や温感つきフットマッサージャーのように、1回に決まった分数だけ使う家電の電気代は、W数×分数で、[フットバス（足湯器）の電気代は1回いくら？](footbath-denkidai.html)で計算しています。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
