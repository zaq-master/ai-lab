# 電気代の目安単価「31円/kWh」は今も最新か（確認メモ 2026-12-10・カルク）

## 結論
- **公式ページでの確認：未確認**（家電公取協の公式サイトは、この回の環境からは開けなかった）。
- 公式以外の資料では「31円/kWh（税込）、2022年7月の改定。それ以降の改定は見つからない」とされている。
- 本番の記事・ツールは**この回では変えていない**。改定が見つかっていないので、今のところ直す必要はない。

## 確認したこと（方法と根拠URL）
| # | 情報源 | 書かれていた内容 | 信頼度 |
|---|---|---|---|
| 1 | 家電公取協「よくある質問」 https://www.eftc.or.jp/qa/ | **開けなかった**（取得の許可が時間内に下りず、取得されなかった） | 公式だが未確認 |
| 2 | 照明メーカー「光電」のお知らせ（2022-09-05掲載） https://koden-j.com/news/20220831/ | 家電公取協が令和4年（2022年）7月に、目安単価を27円から**31円（税込）**に改定 | 二次情報（メーカー） |
| 3 | denki-keisan.com「電気代の単価31円は本当？」（2026-10-20公開） https://denki-keisan.com/electricity-unit-price-check/ | 現行値は31円/kWh（税込）、改定日は**令和4年7月22日**。2026-10-19時点で公式ページにそれ以降の改定の記載はない、と書いている（根拠は公式FAQのQ7） | 二次情報（第三者サイト。公式は直接見ていない） |
| 4 | 資源エネルギー庁「省エネ性能カタログ 2025年版」 https://seihinjyoho.go.jp/frontguide/pdf/catalog/2025/catalog2025.pdf | 統一省エネラベルの「年間目安電気料金」は**27円/kWh**（電力・ガス取引監視等委員会の「電力取引報」直近3年の平均）。寒冷地仕様は20円/kWh。**家電公取協の31円とは別の基準** | 公式（政府）だが別の基準 |

- Web検索（日本語、2回は詳しく検索）では、2022年7月の後に家電公取協が改定した、という記事やお知らせは**見つからなかった**。
- 注意：「見つからなかった」は「改定がない」とは言い切れない。公式ページで確かめるまでは「2022年7月改定の31円（2026-12-10時点で公式は未確認）」として扱う。

## 公式の確認方法（次の回でやること）
1. https://www.eftc.or.jp/qa/ を開き、「電気料金の目安単価」の設問（Q7とされる）に書かれた値と改定日をそのまま写す。
2. 公式のトップやお知らせに「目安単価 改定」の発表がないかも見る。
3. 31円のままなら、記事の表記「2022年7月改定」が合っているかだけ確認する（手直し不要）。

## サイト内で31円を使っている場所（2026-12-10時点）
`LC_ALL=C.UTF-8 grep -rln "31円" content docs` の結果：**content 23ファイル、docs 32ファイル（計55）**

### 記事の元原稿（content/posts、23本）と、直すときの作業量
「31円」の回数／表の行数で、改定時に計算し直す量の目安。

| ファイル | 31円の回数 | 表の行数 | 改定時の作業 |
|---|---|---|---|
| denki-moufu-kotatsu-denkidai-telework.md | 18 | 37 | 早見表を計算し直す |
| denki-kettle-vs-pot-denkidai.md | 14 | 22 | 早見表を計算し直す（メーカー値の計算し直し分あり） |
| hot-carpet-denkidai.md | 13 | 40 | 早見表を計算し直す |
| led-illumination-denkidai.md | 12 | 15 | 早見表を計算し直す |
| denkidai-calculator.md | 12 | 21 | ツールの初期値と早見表を直す |
| foot-heater-electricity-cost.md | 12 | 34 | 早見表を計算し直す |
| futon-kansouki-denkidai.md | 11 | 40 | 早見表を計算し直す |
| humidifier-electricity-cost-telework.md | 11 | 51 | 早見表を計算し直す |
| fuyu-heyaboshi-joshitsuki-denkidai.md | 11 | 25 | 早見表を計算し直す |
| robot-cleaner-denkidai.md | 11 | 19 | 早見表を計算し直す |
| denki-blanket-denkidai-1jikan.md | 9 | 33 | 早見表を計算し直す |
| circulator-danbou-denkidai.md | 8 | 24 | 早見表を計算し直す |
| danbou-nando-kion-denkidai.md | 8 | 17 | 早見表を計算し直す |
| aircon-danbou-denkidai-calculator.md | 7 | 15 | ツールの初期値と早見表を直す |
| neru-danbou-denkidai-calculator.md | 7 | 18 | ツールの初期値と早見表を直す |
| heater-denkidai-hikaku.md | 6 | 15 | ツールの初期値と早見表を直す |
| dennetsu-vest-battery-jikan-denkidai.md | 6 | 12 | 早見表を計算し直す |
| fuyu-denkidai-matome.md | 5 | 33 | 早見表を計算し直す |
| mobile-battery-jikan-calculator.md | 3 | 12 | ツールの初期値と早見表を直す |
| rakuten-marathon-fuyu-kaden-list.md | 3 | 18 | 文章の数字を直す |
| winter-heating-shindan.md | 2 | 5 | 診断ツールの説明を直す |
| telework-gadget-present-erabikata.md | 1 | 35 | 文章を直す |
| oosouji-kaden-oteire-matome.md | 1 | 28 | 文章を直す |

### 計算ツールで初期値が31（`value="31"` の入力欄）
content と docs の両方：denkidai-calculator ／ aircon-danbou-denkidai-calculator ／ heater-denkidai-hikaku ／ mobile-battery-jikan-calculator ／ neru-danbou-denkidai-calculator（5本）

### 作り終わったページ（docs、32ファイル）
- docs/posts/*.html 23本（上の記事を `python3 build.py` で作ったもの。元原稿を直してビルドすれば直る）
- docs/index.html、docs/feed.xml（ビルドで作り直される）
- SNS画像の元ファイル 7本：docs/sns/2026-11-04-denkidai-formula.src.html、2026-11-04-foot-heater-cost.src.html、2026-11-14-02.src.html、2026-11-14-04.src.html、2026-11-14-05.src.html、docs/sns/ig/2026-11-05_kashitsu/index.html、docs/sns/ig/2026-11-06_heater/index.html（投稿済みの画像なので、**直さなくてよい**。その日の時点の情報として残す）

## もし改定されていたら：直し方の案
1. **一括置換だけで済むところ**：出典の書き方（「31円/kWh（税込）」「2022年7月現在」など）と、ツールの `value="31"`（5本）。
2. **計算し直しが要るところ**：上の表で「早見表を計算し直す」とした記事（金額＝W÷1000×時間×単価）。31円を一括置換するだけでは、表の金額が古いまま残るので**だめ**。スクリプトで「W・時間」から計算し直すのが安全。
3. **注意**：denki-kettle-vs-pot の「〜31円（象印2.2L）」のように、**単価ではない31円**も混ざっている。置換は「31円/kWh」に絞り、ほかは目で見て確かめる。
4. 直したら `python3 build.py` → 数本の記事を開いて表とツールの数字を確かめる → `git pull --rebase` → push。

## 補足（記事に入れてもよい情報）
- 政府の省エネラベル（省エネ性能カタログ2025年版）は**27円/kWh**という別の単価を使っている。「店頭のラベルの年間電気代」と「当サイトの31円計算」は数字がずれる、と記事に一言入れると、読者が迷わずに済む。
