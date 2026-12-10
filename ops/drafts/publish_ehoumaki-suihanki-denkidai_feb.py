"""2月向け（節分）：恵方巻の酢飯を炊飯器で炊く電気代 記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：節分 2/3 の1週間前＝1/27ごろ）ので --date が必須。
2027-01-20〜2027-02-03 だけ受け付ける（節分を過ぎたら「節分の前に読む」記事として遅いので出さない）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_ehoumaki-suihanki-denkidai_feb.py --date 2027-01-27 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_ehoumaki-suihanki-denkidai_feb.py --date 2027-01-27           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_ehoumaki-suihanki-denkidai_draft.md → content/posts/ehoumaki-suihanki-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  本文途中の「公開前TODO」コメント：ご飯の保温の記事（gohan-hoon-vs-reitou-denkidai、12/23公開予定）が content/posts にあれば
  箇条書きの最後に1行＋関連記事に1行を入れ、無ければコメントごと消す、
  商品枠 suihanki（KEYWORDS・products.json とも登録済み。make_links は実行してリンクを確かめる）、
  逆リンク1か所：ご飯の保温の記事の「## 選ぶときの注意点」の最後の箇条（炊き直すより保温が得な場面も）の直後に1行
  （リンク追加だけなので相手の記事の updated は変えない。12/28 の鍋スクリプトが触る「まとめ」の段落とは別の行）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "ehoumaki-suihanki-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 20), datetime.date(2027, 2, 3))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "節分 2/3 を過ぎたら出さない"
GOHAN = "[ご飯の保温と冷凍→レンジ、電気代はどっちが安い？](gohan-hoon-vs-reitou-denkidai.html)"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_ehoumaki-suihanki-denkidai_draft.md",
    key="suihanki", kw="炊飯器 5.5合", label="炊飯器",
    inline=[
        ("公開前TODO：ご飯の保温記事", "gohan-hoon-vs-reitou-denkidai",
         f"- 残ったご飯を保温するか冷凍するかの電気代は、{GOHAN} で計算しています。",
         f"- {GOHAN}"),
    ],
    edits=[
        ("gohan-hoon-vs-reitou-denkidai.md",
         "- **炊き直すより保温が得な場面も**：数時間以内に食べるなら保温が安く、炊飯1回（31円/kWhで約5円）を減らせるなら、まとめて炊いて冷凍する方法も選択肢になります",
         "after",
         "- **炊飯1回の電気代を機種別に見るなら**：メーカー公表の炊飯時消費電力量(Wh)で計算した[恵方巻の酢飯、炊飯器で炊くと1回いくら？](ehoumaki-suihanki-denkidai.html)にまとめています"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
