# 出典メモ：花粉の時期の部屋干し 浴室乾燥の電気代（ペンネ／2026-12-11 10:10 深掘り）

対象：ops/drafts/article_haru-heyaboshi-yokushitsu-kansou-denkidai_draft.md ／ 公開スクリプト ops/drafts/publish_haru-heyaboshi-yokushitsu-kansou-denkidai_feb.py
閲覧方法：WebSearch で見つけたURLを WebFetch で読んだ（本文を読めたものだけ採用）。curl は proxy で拒否（mitsubishielectric.co.jp）。

## 確認できた（本文に使った）
| 事実 | 出典 | 備考 |
|---|---|---|
| BS-161H-2／BS-161H-BK-2（100V）強乾燥1190W・弱乾燥1130W、BS-261H-2（200V）2020W・1920W（定格消費電力 50/60Hz 共通の表記） | https://www.max-ltd.co.jp/support/download/dry-fan/torisetsu/siryou/bs-161h-2_jb37888_0002_t.pdf | 同じ取説：「乾燥・暖房運転時には、浴室の温度により自動的にヒーターを入切します。」／強・弱乾燥の初期設定3時間（かぜ乾燥6時間）／型式は「リモコンの右下に表示」／「暖房運転で衣類の乾燥はしないでください。」／油の付いた衣類は乾燥させない（自然発火）／「洗濯物は十分脱水しましょう。」／ランドリーパイプにぶら下がらない・重い物を干さない／乾燥不十分なら時間を足す |
| BS-161H-2 乾燥（強）1,190W・約37円/時間（31円/kWh） | https://faq.max-ltd.co.jp/faq/show/656?site_domain=default | FAQ 2022/09/16公開・2024/05/16更新。検算1190×31÷1000＝36.89円で一致 |
| BS-133HM-2（AC100V）乾燥［標準］1100／1150W（50/60Hz） | https://www.max-ltd.co.jp/support/download/dry-fan/torisetsu/siryou/bs-133hm-2_s.pdf | 製品仕様書 作成日2024.11.07。BS-133HM-1（2022.12.05）も同じ値（本文には未掲載） |
| BS-133HA-1（AC100V）乾燥1260／1270W | https://www.max-ltd.co.jp/support/download/dry-fan/torisetsu/siryou/bs-133ha-1_s.pdf | 製品仕様書 2021.12.20 |
| BS-133EHA-1（AC100V）乾燥1260／1270W | https://www.max-ltd.co.jp/support/download/dry-fan/torisetsu/siryou/bs-133eha-1_s.pdf | 製品仕様書 2021.11.22。BS-132EHA-1 も同値（本文には未掲載） |
| TOTO：品番は本体の安全表示のラベルで確認できる／電気代のめやすは27円/kWh（2021年8月） | https://search.toto.jp/tr/F06775N_202111.pdf | TYB3111G ほかの取説。**消費電力の表は文字が崩れて行と値の対応が取れず、数値は不採用** |
| スギ・ヒノキは春が中心（p.17）／洗濯物や布団を外に干さないように（p.27） | https://www.env.go.jp/chemi/anzen/kafun/2022_full.pdf | 環境省 花粉症環境保健マニュアル2022（2022年3月改訂版） |
| スギ花粉は2〜4月頃／多い日＝晴れて気温が高い日・空気が乾燥して風が強い日・雨上がりの翌日／洗濯物や布団の外干しを控える | https://www.mhlw.go.jp/content/10905000/001291431.pdf | リーフレット「花粉症対策」2024年1月。ページ上に発行者名なし → 本文は「厚生労働省のサイトに載っているリーフレット」と表記 |
| 衣類乾燥除湿機5製品 195〜715W（1時間約6.0〜22.2円） | 公開済み記事 content/posts/fuyu-heyaboshi-joshitsuki-denkidai.md の表（2026-11-20 公式確認） | **今回は公式ページを開き直せていない**（jp.sharp の閲覧許可が応答なし）。公開前に照合 |

## 確認できなかった（本文に書いていない）
- 三菱電機 V-141BZ5・V-142BZ5 等：製品ページ（displayProduct.do?pid=320524/320525）は読めたが消費電力の記載なし。納入仕様書PDF（dl.mitsubishielectric.co.jp/…/v-142bz5_0_sn.pdf）は閲覧許可が応答なし、仕様CSVはバイナリで読めず、取説PDF（2202875h19001_ib.pdf）はログイン画面へリダイレクト → **未確認**
- パナソニック FY-13UG7E：品番ページ（www2.panasonic.biz/scvb/…）は取得エラー、取説PDF（www2.panasonic.biz/ideacontout/2018/02/23/…）は robots で取得不可。総合カタログ fan.pdf には 24UWY5 系（200V・予備暖房強時2,425/2,475W）しかなく乾燥の値なし。FY-14UWYL4・FE-14UWYL3 の公式ページは「予備暖房時・入浴暖房強時 1405W」のみで乾燥の値なし → **未確認**
- TOTO TYB3111G の乾燥W数（上記のとおり表が読めない）→ **未確認**
- 環境省マニュアル分冊（2_chpt2.pdf・3_chpt3-1.pdf）・シャープ CV-SH150 仕様：今回は閲覧許可が応答なし（2022全体版で代替）
- 乾くまでの時間（マックス取説には「かぜ乾燥 衣類2kg相当・20℃で約6時間」のみ。強・弱乾燥の時間は無し）→ 本文に乾燥時間は書いていない
- ヒーターの入切で実際の電力量がどれだけ下がるか → 「最大でこのくらい」とだけ書いた
- 部屋干しで花粉がどれだけ付かないか → 書いていない
- 販売店（sunrefre.jp・seikatsu-do.com・kakaku 等）は参考止まり、数値は不採用

## 検算（python3 Decimal・ROUND_HALF_UP）
1190W：36.9／73.8／110.7（1・2・3時間）、1130W：35.0／70.1／105.1、1150W：35.7／71.3／107.0、1270W：39.4／78.7／118.1、2020W：62.6／125.2／187.9、1920W：59.5／119.0／178.6。
W別早見表・単価別表の値は下書き末尾のメモと同じ。

## 通し確認（作業用コピー /tmp/claude-0/-home-claude-ai-lab/f8ac11d8-c16b-5452-94db-86a5974f12c4/scratchpad/yokushitsu/）
- repo：布団クリーナー（2/6）→ この記事（2/20）の順に --allow-early で実行 → build OK（44本）・content_guard 0件・mobile_check 0件・check_affiliate OK・site_health 0件。逆リンク2か所＋布団クリーナーへの条件つき1行が入った
- repo2：この記事だけ → 布団クリーナーへの逆リンク・条件つき1行は飛ばす表示、点検4種とも問題0
- 本番リポジトリの content/・ops/make_links.py・products.json は未変更
- 気づき：本文の確認日を「2026-12-11確認」と書くと、スーパーSALEの終了日（12/11）と同じ文字列のため content_guard が「期限の直書き」と誤検出した → 本文は「2026年12月確認」にした（公開日に再確認日へ書き換える前提。スクリプトも注意を出す）
