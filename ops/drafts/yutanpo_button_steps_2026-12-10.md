# 湯たんぽボタン：12/10 12:00 アフィリ回 向け手順書（2026-12-09 深掘り・カルク）

## 結論：足す必要なし（もう置いてある）→ この backlog 項目は✅で閉じてよい

17:05 分析①の仮説「湯たんぽを比べている2記事に湯たんぽのボタンが無い」は**誤り**でした。

| 確認したこと | 結果 |
|---|---|
| ops/make_links.py の KEYWORDS | `"yutanpo": "湯たんぽ"` は**既にある**（33行目）。`"yutanpo-juden": "湯たんぽ 充電式"` とは別の枠 |
| content/products.json | `yutanpo`（ラベル「湯たんぽ」）の html は**作成済み**（楽天の検索結果「湯たんぽ」へのもしもリンク） |
| neru-danbou-denkidai-calculator.md | 98行目 `<!-- products: denki-moufu,yutanpo,thermo-hygrometer,smart-remote-sensor -->`（計算ツールの直後・「使い方」の前） |
| denki-moufu-kotatsu-denkidai-telework.md | 109行目 `<!-- products: yutanpo -->`（「湯たんぽと電気毛布、どっちが安い？」の節の最後） |
| 公開HTML（docs/posts/） | 2ページとも「候補の商品 PR」枠の中に**「湯たんぽ」ボタンが出ている**（neru 5個・denki-moufu 5個のボタンのうち各1個） |
| 入った時期 | 遅くとも12/8 01:12（commit 3141039＝この複製で最古のコミット）には置かれていた |
| ほかに湯たんぽボタンがある記事 | futon-kansouki・fuyu-denkidai-matome・telework-gadget-present-erabikata（合計**5記事**で使用） |

### なぜ17:05で「0個」に見えたか（再発防止）
この環境は `LANG` が空のため、`grep -o '楽天市場で「[^」]*」を探す'` のような日本語の文字クラスが**バイト単位で崩れ**、1ページに5個あるボタンが**1個**にしか数えられない（実測：neru の公開HTMLで LANG 空→1件、`LC_ALL=C.UTF-8` 付き→5件）。
→ ボタンの数え方は `python3 ops/check_affiliate.py`、または `grep -o 'prod-l">[^<]*'`（ラベルは ASCII の区切りで取れる）、日本語で grep するなら `LC_ALL=C.UTF-8` を付ける。

## 「湯たんぽ 充電式」枠（yutanpo-juden）をどうするか
**残す（使わない）**。理由：お湯を入れる型の記事には「湯たんぽ」枠が既に合っており、充電式は電気代の前提（ケトルで沸かす分だけ）が違うため、今の2記事に置くと本文と食い違う。充電式の電気代を扱う記事を書くときまで寝かせる（消すと products.json の変更が増えるだけで得がない）。

## 本文の前提との矛盾チェック
- neru：結論「湯たんぽ（2Lを電気ケトルで1回沸かす）は約5.9円」・159行目「湯たんぽはお湯を沸かす分だけの計算」→ 置いてある「湯たんぽ」（検索語：湯たんぽ）と矛盾なし
- denki-moufu：85行目「湯たんぽ自体は電気を使わないが、中に入れるお湯を沸かす電気代・ガス代がかかる」→ 同上
- 2記事とも冒頭に「AI作成・実機レビューではない」の注記あり。ボタン枠は build.py が自動で「PR」バッジと「※広告リンクです…実機レビューではありません」を付ける（記事に手書きは不要）

## 作業用コピーで試した結果（本番は変更なし）
- 作業用コピー：scratchpad 配下に `cp -r` → `python3 build.py` 終了コード **0**、ビルドし直しの差分 **0**（docs が最新と一致）
- `python3 ops/check_affiliate.py`：**OK**（記事 **41本**・楽天ボタン **179個**・枠 52個中 48個使用）
- 未使用の枠：cassette-konro・suihanki・takujo-ih・yutanpo-juden
- ops/tests/content_guard.py：OK（41記事）※監査で確認
- 何も足さないため、記事数・ボタン数の +2 は**発生しない**（当初の想定どおりに足すと、同じページに湯たんぽボタンが2個重複する）

## 12:00 の回でやること
1. ops/backlog.md の【17:05追加】湯たんぽ項目を「✅ 置き済み（12/8 3141039）。17:05の0個はgrepの文字化けによる数え間違い」で閉じる
2. 空いた時間は backlog の次の項目へ（未使用の枠 cassette-konro・suihanki・takujo-ih は、商品枠を作っただけで記事に置かれていない＝こちらの方が「押す先が無い」に近い候補）
3. ops/decisions.md に1行：「ボタン数は check_affiliate.py で数える（日本語grepは LANG 空で数え間違うため）」

パッチ：**なし**（変更不要のため）。
