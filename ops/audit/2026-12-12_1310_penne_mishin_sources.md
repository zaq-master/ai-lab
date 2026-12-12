# 出典メモ：ミシンの電気代（入園・入学グッズの手作り）（ペンネ／2026-12-12 13:10 深掘り）

対象：ops/drafts/article_mishin-denkidai_draft.md（公開スクリプト ops/drafts/publish_mishin-denkidai_feb.py）
読み方：WebSearch で探し、WebFetch で本文を読んだ。読めなかった・記載がなかったものは「未確認」。

## 確認できた（本文で使用）
| 事実 | URL | 備考 |
|---|---|---|
| ジャノメ シェーネH5500：使用電圧 100V 50／60Hz、消費電力 35W | https://www.janome.co.jp/products/sewing_machine/normal/schone-h5500.html | 販売終了表示なし。照明の記載なし |
| ジャノメ JC8030：消費電力 40W、使用電圧 100V 50Hz/60Hz、照明 LEDライト（３灯） | https://www.janome.co.jp/products/sewing_machine/normal/jc8030.html | 販売終了表示なし。40Wにライト分が含まれるかは書かれていない |
| ジャノメ 1200D（オーバーロックミシン）：使用電圧 100V 50/60Hz、消費電力「110W/ランプ100V 15W」 | https://www.janome.co.jp/products/sewing_machine/lock/lock_1200d.html | 本文は足した125Wで計算 |
| 目安単価31円/kWh | https://kadenfan.hitachi.co.jp/support/rei/q_a/a115.html | 既存記事と同じ表記（今回は開き直していない） |

## 確認できなかった・使わなかった
- ジャノメ 442型DX（52W）https://www7.janome.co.jp/gakuhan/product/442dx/ ：学校向けサイト・学校特価の製品 → 家庭向けの表から外した
- ブラザー PS102・PS202/PS203・A31・刺しゅうミシン CR2500（販売終了）の製品ページ：消費電力の記載なし
- ブラザーのカタログPDF（download.brother.com/pub/jp/j-hsm/catalog/cr2500.pdf）：閲覧の許可が応答なしで**読めず＝未確認**。af200.pdf・hs501.pdf・nx2800dw.pdf も未取得
- ジャノメの家庭用ミシン一覧ページ（janome.co.jp/products/sewing_machine/normal/）：閲覧の許可が応答なしで読めず
- JUKI 家庭用ミシンスペック比較表（41機種）・HZL-28：消費電力の行なし（保存コピー 2026-11-22）
- ジャノメ H5500 の取扱説明書PDF（www7.janome.co.jp/search/download/?pdf=H5500_71.pdf）：取得結果は販売ページ相当で、ランプW数・電源の注意書きは得られず
- 縫っていない間の消費電力・ライト分の内訳：どの公式ページにも記載なし → 本文は「電源を入れている間ずっと最大」で上限寄り
- 比較サイト（rank-king.jp/article/27681、my-best.com/566、osusume.mynavi.jp/271）：読んでいない・使っていない

## 検算（python3 Decimal・ROUND_HALF_UP）
式：W × 分 ÷ 60 ÷ 1000 × 31円。35W：30分0.54／1時間1.09／3時間3.26／5時間5.43／10時間10.85。40W：0.62／1.24／3.72／6.20／12.40。125W：1.94／3.88／11.63／19.38／38.75。W別 30W 0.47/0.93/2.79/9.30、50W 0.78/1.55/4.65/15.50、80W 1.24/2.48/7.44/24.80、100W 1.55/3.10/9.30/31.00。単価違いの例（40W・1時間）25円 1.00／40円 1.60（監査後に表を1文へ）

## 通し確認（作業用コピー＝origin/main e7ac314 の git worktree、確認後に削除）
- --check OK（何も書きかえない）、範囲外の日付（2027-04-01）・--date なし・公開日前（--allow-early なし）は止まる
- 本番（--allow-early）：記事1本（mishin-denkidai.md）＋KEYWORDS/products.json に kateiyou-mishin 追加＋make_links filled 1＋逆リンク1か所（denkidai-calculator のよくある質問）。条件つき関連記事2行（一人暮らし・布団圧縮袋）は未公開のため足さない。二重実行は止まる
- build：**43記事**。content_guard 0件／mobile_check 46ページ・問題0件／check_affiliate **ボタン181個**（180→181）OK／site_health 46ページ・問題0件
- 注意表示：単価出典の「2026-11-04確認」は既存記事と同じ表記のまま（公開日に開き直したら直す）

## 監査の直し（2026-12-12、ops/audit/2026-12-12_1310_kansa.md 1-11・1-9）
- 本文 4,210字 → **3,963字**（コメント・空白を除く）：単価別の表を1文に、FAQ「他のサイトの数字と合わないのは？」を削除、「モーターは縫っている間に動く」を「縫っていない間も同じ電力とは限らないため多めになりやすい」に弱めた
- 再通し（origin/main e7ac314 の worktree、確認後に削除）：--check OK・本番相当OK・二重実行は止まる／**43記事・ボタン181個**／content_guard 0件・mobile_check 46ページ問題0件・check_affiliate OK・site_health 問題0件
