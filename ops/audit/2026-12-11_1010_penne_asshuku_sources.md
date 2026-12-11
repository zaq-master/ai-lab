# 出典メモ：布団圧縮袋を掃除機で吸う電気代（ペンネ／2026-12-11 10:10 深掘り）

対象：ops/drafts/article_futon-asshuku-bukuro-denkidai_draft.md（公開スクリプト ops/drafts/publish_futon-asshuku-bukuro-denkidai_mar.py）
読み方：WebSearch で探し、WebFetch で本文を読んだ。読めなかった・記載がなかったものは「未確認」。

## 確認できた（本文で使用）
| 事実 | URL | 備考 |
|---|---|---|
| パナソニック MC-P6J：紙パック式、消費電力 1000～約200W、吸込仕事率 650～約60W | https://panasonic.jp/soji/products/MC-P6J/spec.html | 現行ページとして取得 |
| パナソニック MC-K11W：紙パック式、消費電力 1000～約150W、吸込仕事率 610～約60W | https://panasonic.jp/soji/products/MC-K11W/spec.html | 同上 |
| パナソニック MC-P80W：紙パック式、消費電力 1000～約200W、吸込仕事率 590～約60W | https://panasonic.jp/soji/products/MC-P80W/spec.html | 同上 |
| 日立 CV-PD30：紙パック式、消費電力 (1,190W〜約240W)、吸込仕事率 680W〜約110W | https://kadenfan.hitachi.co.jp/clean/lineup/cvpd30/ | **保存コピー（保存日不明）**。公開前に開き直す |
| ニトリ 凹凸ノズル対応 布団圧縮袋 DB001：「吸引時間の目安は1分以内です。」「掃除機で2分以上、吸引をすると掃除機に負担がかかり故障の原因になります。」連続2枚以上は掃除機の熱が冷めてから／紙パック・サイクロン可、排気循環式不可／保存期間約6ヵ月／羽毛の割合による条件あり | https://www.nitori-net.jp/ec/product/8491086/ | **保存コピー 2026-11-05**。公開前に開き直す |
| デコホーム（ニトリ）布団用圧縮袋 NM13：2分以上の吸引は故障の原因／キャニスター型向け、スティック・ハンディ・排気循環式は不可／連続2枚以上は時間をおいて／保存期間約6ヵ月 | https://www.nitori-net.jp/ec/product/2115200001400s/ | 分数の目安は記載なし |
| ニトリ 防ダニ手押し圧縮袋（L）：「掃除機がいらない手押しタイプ」「手で押すため、完全な圧縮はできません」「収納物は圧縮前に十分乾燥させてください」 | https://www.nitori-net.jp/ec/product/4900309025086/ | |
| 目安単価31円/kWh | https://kadenfan.hitachi.co.jp/support/rei/q_a/a115.html | 既存記事と同じ表記（今回は開き直していない） |

## 確認できなかった・使わなかった
- 掃除機の運転モード（強・中・弱）とW数の対応：仕様ページは幅だけ → 本文は最大値で「上限寄り」
- 日立 CV-VP5（1,000W〜約300W）：「在庫品限り」表示・保存コピー → 不採用
- アイリスオーヤマ：取扱説明書ページ（irisohyama.co.jp/products/manual/98）は型番・本文なし、ASK-TM のサポートページは動画リンクだけ → 吸引時間は**未確認**
- 東和産業・オリエントの公式ページ：検索で公式の該当ページが出ず**未取得**（比較・まとめサイトのみヒット＝参考にもしていない）
- デコホーム NP02（https://www.nitori-net.jp/ec/product/2115200005231/）：掃除機で吸うかの記載なし → 不採用
- ヨドバシの PDF（image.yodobashi.com/…/M0000000418.pdf）：圧縮袋ではなくパナソニック掃除機 MC-P850WX の取説。圧縮袋の記載なし → 不採用
- 羽毛・ウールの可否：商品ページに条件はあるが、決まりどおり本文は「布団・袋の表示を確認」だけ
- 比較サイト（rank-king.jp/article/6607、osusume.mynavi.jp/1260/、lifehacker、gizmodo）：本文は読んでいない・使っていない

## 検算（python3 Decimal・ROUND_HALF_UP）
式：W × 分 ÷ 60 ÷ 1000 × 31円。1000W 1分 0.5167→0.52、2分 1.03、30秒 0.26／1190W 1分 0.6148→0.61、2分 1.23、30秒 0.31。5枚：2.58／3.07。10枚：5.17／6.15。単価別（1000W 1分）：25円 0.42・35円 0.58・40円 0.67

## 通し確認（作業用コピー /tmp/claude-0/-home-claude-ai-lab/f8ac11d8-c16b-5452-94db-86a5974f12c4/scratchpad/asshuku/）
- A（今のリポジトリのまま）：--check OK、範囲外の日付・--date なしは止まる、本番（--allow-early）で記事1本＋KEYWORDS/products.json追加＋make_links filled 1＋逆リンク1か所（ロボット掃除機。一人暮らしは未公開で飛ばす）、二重実行は止まる。build 後 mobile_check 0件・check_affiliate OK・site_health 0件。content_guard は確認日「2026-12-11」がSS終了日と一致して2件 → 確認日を公開日に直すと0件
- B（一人暮らし 2/8・布団クリーナー 2/6 を先に公開）：条件つき関連記事2行入り、逆リンク2か所（ロボット掃除機・一人暮らし）、点検4種すべて問題0（48ページ）
