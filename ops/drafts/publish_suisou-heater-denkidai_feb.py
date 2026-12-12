"""寒さのピーク向け：水槽ヒーターの電気代 記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補は手順書 ops/drafts/publish_steps_2027-02_feb3.md の「追加2本」）ので --date が必須。
2027-01-20〜2027-02-28 だけ受け付ける（本文の支援の段落が「1月・2月使用分」で書かれているため2月中に出す。寒さのピーク向けなので早い空き枠が望ましい）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_suisou-heater-denkidai_feb.py --date 2027-01-20 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_suisou-heater-denkidai_feb.py --date 2027-01-20           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_suisou-heater-denkidai_draft.md → content/posts/suisou-heater-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 suisou-heater「水槽用ヒーター オートヒーター」（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  逆リンク1か所：冬の電気代まとめ（fuyu-denkidai-matome）の悩み別早見表の「冬のイルミネーション」の行の直後に1行（2026-12-12 目印を更新）
  （リンク追加だけなので相手の記事の updated は変えない。12月のスクリプト（帰省・冷蔵庫・ご飯・鍋・便座）が同じ表に足すのは
   加湿器・除湿機・スマートリモコン・ケトル・スマートプラグの行の前後で、別の行。1月・2月・新2本のスクリプトはこの記事を触らない）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "suisou-heater-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 20), datetime.date(2027, 2, 28))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "寒さのピーク向け。本文の支援の段落が1月・2月使用分で書かれているため2月中だけ"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_suisou-heater-denkidai_draft.md",
    key="suisou-heater", kw="水槽用ヒーター オートヒーター", label="水槽用ヒーター",
    edits=[
        ("fuyu-denkidai-matome.md",
         "| 冬のイルミネーションの電気代を知りたい | [LEDイルミネーション・ツリーライトの電気代は？](led-illumination-denkidai.html) |",  # 2026-12-12 19:10 ペンネ：12/11 19:49 の commit 36a78b4 でこの行の文字が変わったため目印を今の行に合わせた
         "after",
         "| 熱帯魚・メダカの水槽ヒーターの電気代を知りたい | [水槽ヒーターの電気代は1か月いくら？](suisou-heater-denkidai.html) |"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
