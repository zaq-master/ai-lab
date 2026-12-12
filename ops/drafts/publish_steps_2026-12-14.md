# 12/14（月）11:00 電気毛布と湯たんぽ（お湯・充電式）1晩いくら？ 公開手順（2026-11-25 03:00 ペンネ 試しで通し確認済み）

## ★ 12/14 11:00の回への引き継ぎ（2026-12-12 23:05 最新main 3201cd2 で再通し）
**結果**：作業用コピーで `python3 ops/drafts/publish_yutanpo_2026-12-14.py --allow-early` → 「OK：記事1本＋内部リンク7か所（Y1〜Y7）」
- build OK／content_guard OK（**43記事**）／mobile_check **46ページ**×4画面 問題0／site_health 公開46ページ 問題0／check_affiliate OK（**183ボタン**、未使用 cassette-konro・suihanki・takujo-ih＝12/23・12/28で埋まる）
- 記事を指すリンク元7記事・サイトマップ1件・【PR】と電脳アリス表記あり。2回目の実行は「二重実行」で止まり何も書きかえない（確認済み）
- 変わるのは content/posts の新記事1本＋既存7記事（9行追加・1行変更）と docs/ の再生成分

**当日の手順（これだけ）**
1. `git checkout main && git pull --rebase`
2. `python3 ops/drafts/publish_yutanpo_2026-12-14.py`（12/14当日なので `--allow-early` は付けない）
3. `python3 build.py` → 上の4つのチェック。数字が **43本・183個・46ページ・問題0** ならOK（12/13中に他の記事が増えていれば、その分だけずれてよい。問題0が条件）
4. `git add -A && git commit` → `git pull --rebase` → `git push`。公開後 https://zaq-master.github.io/ai-lab/posts/yutanpo-vs-denki-blanket.html が開くことを確認（数分かかる）

**失敗したとき**
- スクリプトが「止めた：…」→ 何も書きかわっていない。理由の行を読んでログに書き、手で直さず次へ（差し込み位置ずれなら下の「止まる条件」参照）
- チェックで問題が出た（push前）→ `git checkout -- . && git clean -fd content docs` で元に戻し、ログとSlackに状況を書く
- push後に不具合 → `git revert HEAD` → build → push で公開前に戻す

**1コマンド版**：`python3 ops/drafts/publish_yutanpo_2026-12-14.py`（下の2〜4・7をそのまま実行。12/2イルミ・12/8帰省と同じ作り）

1. `git pull --rebase`
2. 下書きを移す：ops/drafts/article_yutanpo-vs-denki-blanket_draft.md → content/posts/yutanpo-vs-denki-blanket.md（date は 2026-12-14 のまま）
3. **この下書きに下書きメモは無い**（front matter から始まる）。消すものは無し
   - ⚠️ `<!-- products: denki-moufu,yutanpo,yutanpo-juden -->`（早見表の直後）は**絶対に消さない**（楽天ボタンの目印。残るコメントはこの1個だけ）
4. KEYWORDS の追加は**不要**：denki-moufu・yutanpo・yutanpo-juden の3枠とも ops/make_links.py の KEYWORDS と content/products.json（リンク入り）に登録済み（yutanpo-juden は 11/24 追加）。make_links の実行もいらない
5. `python3 build.py` → `python3 ops/tests/content_guard.py`・`python3 ops/tests/mobile_check.py`・`python3 ops/check_affiliate.py`・`python3 ops/tests/site_health.py`
6. 期待値（2026-11-25 ペンネ 再通し：作業用コピーで時計を 12/14 11:30 にずらし、11/30大掃除→12/2 **LEDイルミ**→12/8帰省→12/10鍋→この記事 の順に実スクリプトを適用。日程入替でご飯記事は12/23へ移動したので、12/14時点ではご飯記事は**無い**のが正常）：
   | 状態 | 記事 | 楽天ボタン | 公開ページ |
   |---|---|---|---|
   | 12/10 鍋まで | 40 | 168 | 43 |
   | ＋この記事 | **41** | **171**（+3） | **44** |
   - （入替前の「12/2ご飯入り：帰省まで165・鍋あり170」の数字は古い。使わない。鍋が遅れて未公開の場合は今回試していないので、4つのチェックの結果で確認する）
   - この記事のボタンは**3個**（電気毛布・湯たんぽ・充電式湯たんぽ）
   - content_guard OK（41記事）／mobile_check 44ページ×4画面 問題0件／site_health 公開44ページ 問題0件／check_affiliate OK（未使用の枠は **suihanki の1つだけ**＝12/23ご飯記事で埋まる）
   - 【PR】1・「AI（電脳アリス）が作成」1・実機レビューでない旨あり・`#pr-osusume` の飛び先あり・表6つ
   - サイトマップ・トップ・RSS に各1件、アイキャッチSVG（docs/posts/yutanpo-vs-denki-blanket.svg）・OGP画像（docs/og/yutanpo-vs-denki-blanket.png）あり
   - 文中リンク6本（neru-danbou-denkidai-calculator・denki-blanket-denkidai-1jikan・denki-kettle-vs-pot-denkidai・futon-kansouki-denkidai・smart-plug-guide・fuyu-denkidai-matome）の先あり
   - HTMLに 下書きメモ・ペンネ・カンサ・照合・ops/・content/posts が0件（「2026-11-24」は記事本文の確認日なので出てよい）
7. 同時に内部リンク4か所（下）＋**12/11 23:05追加のY5〜Y7（ケトル・暖房比較・冬の電気代まとめ。スクリプトに組み込み済み＝手で足す作業は不要）**。**リンク追加だけなので `updated` は変えない**
8. 確認後 commit & push（push前に `git pull --rebase`）

## 最新の期待値（2026-12-02 11:06 再通し・記事40本＝SS買いまわり計算追加後）
作業用コピーで 12/8帰省 → 12/10年賀状 → この記事 の順に実スクリプトを `--allow-early` で適用：
- 記事 **43本**／楽天ボタン **183**／公開 **46ページ**（上の表の41・171・44は古い）
- content_guard OK（43記事）／mobile_check 46ページ×4画面 問題0／site_health 問題0／check_affiliate OK（未使用：cassette-konro・suihanki・takujo-ih＝12/23ご飯・12/28鍋で埋まる）
- この記事：【PR】あり（2個目は関連記事欄のSS記事の題名）・AI作成1・実機レビューでない旨あり・表6・楽天ボタン3・#pr-osusume あり・公開日2026-12-14・メモ語0
- サイトマップ・トップ・RSS に各1件、アイキャッチSVG・OGP画像あり、Y1〜Y7の7記事からリンクあり

## 2026-12-03 11:07 再通し（同じ手順・作業用コピー）
- 12/8帰省 → 12/10年賀状 → この記事 を `--allow-early` で適用：記事 **43本**／楽天ボタン **183**／公開 **46ページ** ＝12/2の期待値と一致
- content_guard OK（43）・mobile_check 46ページ×4画面 問題0・site_health 問題0・check_affiliate OK（未使用 cassette-konro・suihanki・takujo-ih）
- この記事：【PR】2（1個は関連記事欄）・電脳アリス表記あり・実機レビューでない旨あり・表6・公開日12/14・メモ語0／サイトマップ・トップ・RSSあり／アイキャッチ・OGPあり／4記事からリンク

## 止まる条件（止まったら何も書きかえない）
- 記事がもう content/posts にある（二重実行）
- 日本時間の今日が 12/14 より前（試しのときだけ `--allow-early`）
- 下書きの date が 2026-12-14 でない／コメントが products の1個以外／PR・AI作成・実機レビューでない旨が無い
- 文中リンク先6本のどれかが無い／3枠のどれかが KEYWORDS か products.json（リンク入り）に無い
- 差し込み位置の行が「ちょうど1行」でない、またはリンク済み
- 書き込み途中のエラー → 全部元に戻して止まる（試しで、2回目の書き込みをわざと失敗させ、content/posts の全ファイルが元とハッシュ一致を確認）

## 内部リンク Y1〜Y4（寝具・暖房系だけ。大掃除・ご飯・帰省・鍋・スマホ寒さのスクリプトが触る記事とは重ならない）
位置の行は 2026-11-25 時点で各記事に1行だけ（行全体一致）。

### Y1. neru-danbou-denkidai-calculator.md（寝るときの暖房 計算ツール）Q「湯たんぽがいちばん安いなら…」の回答（`A. 上の早見表の前提（単価31円/kWh）では湯たんぽ（約5.9円）が…の節にあります。`）の**直後**に空行＋1段落
```

実際の製品のメーカー公表値（電気毛布の温度段階ごとの消費電力量・充電式湯たんぽの蓄熱時間・ケトルの沸とう時間）で1晩を計算した例は、[電気毛布と湯たんぽ（お湯・充電式）1晩いくら？](yutanpo-vs-denki-blanket.html)にまとめています。お湯の量・W数の前提がこのツールの初期値と違うため、金額の順番も同じにはなりません。
```
（11/24 カンサ監査 A17「前提が違うので金額も違うと一言添える」に対応）

### Y2. denki-moufu-kotatsu-denkidai-telework.md（電気毛布・こたつ）「寝るときに使う場合は、[寝るときの暖房 一晩の電気代くらべ]…比べられます。」の**直後**に空行＋1段落（その下の `<!-- products: yutanpo -->` はそのまま）
```

仮定の例ではなく実際の製品の数字（電気毛布2機種・充電式湯たんぽ3機種のメーカー公表値）で比べたいときは、[電気毛布と湯たんぽ（お湯・充電式）1晩いくら？](yutanpo-vs-denki-blanket.html)を見てください。
```

### Y3. denki-blanket-denkidai-1jikan.md（電気ブランケット）「エアコン・こたつと比べると？」の箇条の最後（`- 寝る前に布団だけ温めたいなら、[布団乾燥機の電気代…]も参考にしてください`）の**直後**に1行
```
- 寝るときの電気毛布を、湯たんぽ（お湯・充電式）と1晩の電気代で比べるなら → [電気毛布と湯たんぽ（お湯・充電式）1晩いくら？](yutanpo-vs-denki-blanket.html)
```

### Y4. futon-kansouki-denkidai.md（布団乾燥機）「電気毛布・部屋干しとの使い分け」の `- 一晩の暖房を並べて比べたいときは[寝るときの暖房 一晩の電気代くらべ（計算ツール）]…へ` の**直後**に1行
```
- 電気毛布と湯たんぽ（お湯・充電式）を、メーカー公表値で1晩いくらか比べた例は[電気毛布と湯たんぽ（お湯・充電式）1晩いくら？](yutanpo-vs-denki-blanket.html)にあります
```

## 既存記事との役割分け（重複対策・11/25に下書きへ反映済み）
- 計算ツール（neru-danbou）＝自分のW数・お湯の量を入れる／電気毛布・こたつ（denki-moufu-kotatsu）＝仮定のW数で計算方法／電気ブランケット＝ひざ掛け・着る毛布のW数別
- この記事＝**実在の製品のメーカー公表値だけ**で1晩を計算（電気毛布の温度段階別Wh、充電式湯たんぽ3機種は他記事に無い）
- タイトル・説明文を「実際の製品のメーカー公表値」に寄せ、冒頭に「この記事の役割」段落（ツール・電気ブランケットへのリンク、ツール初期値5.9円と前提が違う旨）を追加

## 12/14の回の宿題（スクリプトではやらない）
- 公式ページの数値が変わっていないかの再確認（11/25は WebFetch が許可待ちで開けず。11/24 のペンネ照合＋カンサ監査の2回で一致確認済み）。変わっていたら公開を止めて直す
- 11/25 10時に照合済み：山善2ページ・スリーアップ2ページは数値すべて一致。書き方2か所を下書きで修正（EWT-2532「定格」→「消費電力」、山善取説の「室温15℃・5時間平均」を電気代の注記側の条件として記載）。修正後もスクリプト試し・4チェック問題0（ops/audit/2026-11-25_1000_prepublish_homework.md）
