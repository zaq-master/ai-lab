# 冬の電気代かんたん計算ツール：使える数字の一覧（2026-12-21 09:05 リサーチ回）

会議第8回 決定2「数字はサイト既出・出典ありの値だけ」のための下準備。
**このファイルの値は、すべて公開中の記事（content/posts）に出典つきで載っているもの。** 新しくネットから拾った値は入れていない（この回はページを開いていない）。
10:00 深掘り（設計）はここから選ぶ。ここに無い機種の値は使わない。

## 1. 単価
| 項目 | 値 | 出典（記事に載っている形） | 載っている記事 |
|---|---|---|---|
| 目安単価 | **31円/kWh**（税込、令和4年7月22日改定） | 全国家庭電気製品公正取引協議会「よくある質問」 https://www.eftc.or.jp/qa/ （2026-11-16確認） | futon-kansouki-denkidai |
| 同上（別の書き方） | 約31円/kWh（2022年7月現在） | 日立の家電品 よくあるご質問 https://kadenfan.hitachi.co.jp/support/rei/q_a/a115.html （2026-11-04確認） | heater-denkidai-hikaku ほか多数 |
- ツールの初期値は31、利用者が自分の明細の単価に変えられるようにする（既存ツールと同じ）
- 12/10の確認メモ（denki_tanka_check_2026-12-10.md）：31円以降の改定は見つかっていない

## 2. この冬の支援（値引き）— ツールで「月を選ぶと単価から引く」に使える
| 使用月 | 電気（1kWhあたり） |
|---|---|
| 2026年12月 | 1円 |
| 2027年1月 | 4.5円 |
| 2027年2月 | 4.5円 |
| 2027年3月 | 未定（書かない） |
- 出典：fuyu-denkidai-matome.html#shien-2027（首相官邸の会見 2026-10-29、東京電力エナジーパートナーの案内 2026-11-11＝家庭向け低圧の値）
- 注意書き必須：「実際の値引きは電力会社・契約で変わる。明細の値引き欄で確認」。3月分は数字を入れない

## 3. 機種ごとの値（プリセット候補）
「種類」が違う値を混ぜない：**定格＝その電力で動き続けた場合の最大寄り**、**Wh＝メーカーの標準条件での1時間の平均**。ツールではラベルに必ずどちらかを書く。

### ホットカーペット（パナソニック NKシリーズ、1時間あたり標準消費電力量・室温15℃）
| 機種 | 中 | 高 |
|---|---|---|
| DC-1NK（1畳） | 120Wh | 165Wh |
| DC-15NK（1.5畳） | 185Wh | 255Wh |
| DC-2NK（2畳） | 230Wh | 335Wh |
| DC-3NK（3畳） | 335Wh | 470Wh |
- 出典：https://panasonic.jp/danbo/comparison.html ほか DC-2NK/DC-3NK 仕様ページ（hot-carpet-denkidai、2026-11-20確認）。heater-denkidai-hikaku のプリセットと同じ値

### 足元暖房（foot-heater-electricity-cost、2026-11-18確認）
| 機種 | 値 | 出典 |
|---|---|---|
| アイリス HCM-40S（ホットマット） | 30W | irisohyama.co.jp …/hot-mat/hot-mat-basic-type |
| アイリス HCM-60S（ホットマット） | 72W | 同上 |
| パナソニック DF-59（足温器） | 60W | panasonic.jp/danbo/products/DF-59/spec.html |
| 山善 YPP-182HK（ひざ掛け付きパネル） | 130W | book.yamazen.co.jp/product/detail/I00008536 |
| アイリス APH-16B（デスクパネル） | 160W | irisohyama.co.jp …/desk-panel-heater/ |

### 電気毛布・ひざ掛け（denki-blanket-denkidai-1jikan、2026-11-17確認）
| 機種 | 値 | 出典 |
|---|---|---|
| 山善 YKTPD-15（USB） | 定格15W | 取説PDF yamazenbizcom.jp …/R7H50.pdf |
| アイリス EBK-1206-ZR | 36W | irisohyama.co.jp …/electric-blankets-rug |
| アイリス EBK-1208-ZR | 55W | 同上 |
| 山善 YMK-F43P（掛敷） | 定格75W／1時間 強 約57Wh・適温 約30Wh・弱 約13Wh | 取説PDF yamazenbizcom.jp …/XP703.pdf |
| アイリス EHB-FR1813B-DT（掛敷） | 定格60W | irisohyama.co.jp …/hang-lay-blankets/（yutanpo-vs-denki-blanket） |
- 電気毛布は「定格のまま」だと高く出すぎる → YMK-F43P の Wh（強・適温・弱）を「温度段階で変わる例」として出すのが正直

### 加湿器（humidifier-electricity-cost-telework、2026-11-18／11-20確認）
| 機種（方式・モード） | 値 |
|---|---|
| 象印 EE-FA50（スチーム・加湿時） | 410W |
| パナソニック FE-KXE07（ハイブリッド）パワフル／エコ／おやすみ | 311W／26W／18W |
| アイリス UHM-280S（超音波・強） | 22W |
| 山善 MZ-AA30（超音波・Hi） | 22W |
| パナソニック FE-KXW07（気化）強／中／弱／静か | 14W／8W／5.5W／4W |
- 出典URLは記事109行目（各社公式の商品・仕様ページ）

### ふとん乾燥機（futon-kansouki-denkidai）
| 機種 | 値（条件） |
|---|---|
| アイリス FK-C3 | 560W（高温風のとき） |
| 象印 RF-FB20 | 905W（50Hz）／910W（60Hz） |
| 日立 HFK-VL3 | 最大420W |
| パナソニック FD-F06S2 | 445W（50Hz・室温30℃）／460W（60Hz） |
- 使い方は「分」単位（あたため20分・乾燥60分）→ ツールに「分」入力が要る

### 衣類乾燥除湿機（fuyu-heyaboshi-joshitsuki-denkidai）
| 機種 | 値（50Hz／60Hz） |
|---|---|
| 三菱電機 MJ-M120ZX | 除湿・衣類乾燥 325／385W |
| コロナ CD-H1024 | 除湿時（定格）195／230W |
| パナソニック F-YZUX60 | 衣類乾燥 仕上げ・速乾465W／おまかせ295W |
| シャープ CV-SH150 | 衣類乾燥（速乾）695／715W、除湿（標準）305W |
| パナソニック F-YEX120B | 除湿225W（周波数別は未確認） |

### サーキュレーター（circulator-danbou-denkidai、アイリス公式）
| 機種 | 値 |
|---|---|
| PCF-BD15TEC-W | 17W |
| PCF-SCC15T | 上下左右首振り時 38W（50Hz）／36W（60Hz） |
| PCF-SDC18T | 35W |

### 蓄熱式湯たんぽ（yutanpo-vs-denki-blanket）
| 機種 | 値 |
|---|---|
| 山善 YTY-S402H | 定格400W・蓄熱 約7分（室温20℃） |
| スリーアップ EWT-2532 | 270W・蓄熱 約12分（室温20℃） |

## 4. 機種の値が「無い」もの（ツールに入れない／例の値として扱う）
- **エアコン**：サイトは式と資源エネルギー庁の省エネポータルだけ。機種の値は無い → 「銘板・カタログのW」を本人が入れる欄のみ（aircon-danbou-denkidai-calculator と同じ）
- **セラミックファンヒーター・オイルヒーター・こたつ**：サイト内は「600W（例）」「1200W（例）」など計算用の例だけ。**特定製品の値として出さない**

## 5. 10:00の設計で決めること（気づき）
- サイトには計算ツールが既に4つある：denkidai-calculator（汎用・複数家電の合計）／heater-denkidai-hikaku（暖房比較、ホットカーペットのプリセット付き）／aircon-danbou-denkidai-calculator／neru-danbou-denkidai-calculator。**同じものを作ると重複**する
- 新しく足せる価値の候補：①上の機種プリセットを「種類→機種→モード」で選べる（今は散らばっている）②**支援の値引き（12月1円・1・2月4.5円）を月で選んで反映**（既存ツールには無い）③「分」入力（ふとん乾燥機・湯たんぽ）
- 内部リンク元の候補（5本以上）：上の記事9本（hot-carpet／foot-heater／denki-blanket／humidifier／futon-kansouki／fuyu-heyaboshi／circulator／yutanpo／fuyu-denkidai-matome）
- 値を写すときは記事の表から（このファイルは控え）。公式ページの再確認は、ページを開ける回で行う
