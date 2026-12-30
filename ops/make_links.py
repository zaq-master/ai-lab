#!/usr/bin/env python3
"""もしも「どこでもリンク」（楽天）を検索キーワードから生成し、content/products.json の html に入れる。
もしもへのログインは不要（a_id は固定）。新しい商品枠を作ったら KEYWORDS に1行足して実行するだけ。
  python3 ops/make_links.py
"""
import json, html
from pathlib import Path
from urllib.parse import quote

A_ID = "5877487"            # もしも：QOLガジェット研究所（楽天市場 promotion 54）
P = "p_id=54&pc_id=54&pl_id=616"
KEYWORDS = {
    "smart-plug-monitor": "スマートプラグ 電力モニター",
    "smart-plug-basic": "スマートプラグ タイマー",
    "smart-remote-std": "スマートリモコン",
    "smart-remote-sensor": "スマートリモコン 温湿度センサー",
    "charger-65w": "USB-C 充電器 65W PD",
    "charger-30w": "USB-C 充電器 30W PD",
    "cable-c2c": "USB-C ケーブル 100W 5A",
    "monitor-light": "モニターライト",
    "monitor-arm": "モニターアーム",
    "foot-heater": "足元ヒーター デスク下",
    "humidifier-vaporize": "加湿器 気化式",
    "humidifier-steam": "加湿器 スチーム式",
    "denki-moufu": "電気毛布 ひざ掛け",
    "kiru-moufu": "着る毛布 電気",
    "thermo-hygrometer": "温湿度計 デジタル",
    "kotatsu-hitori": "こたつ 一人用",
    "ceramic-heater": "セラミックヒーター",
    "circulator": "サーキュレーター",
    "hot-carpet": "ホットカーペット",
    "robot-cleaner": "ロボット掃除機",
    "yutanpo": "湯たんぽ",
    "yutanpo-juden": "湯たんぽ 充電式",
    "futon-dryer": "布団乾燥機",
    "datsuijo-heater": "脱衣所 ヒーター",
    "window-danetsu-sheet": "窓 断熱シート 貼ってはがせる",
    "monitor-light-curved": "モニターライト 曲面モニター対応",
    "monitor-light-remote": "モニターライト リモコン付き",
    "monitor-light-usb-c": "モニターライト USB Type-C",
    "cable-tray": "ケーブルトレー デスク 配線",
    "footrest": "フットレスト デスク",
    "heated-vest": "電熱ベスト USB",
    "mobile-battery-10000": "モバイルバッテリー 10000mAh PSE",
    "joshitsuki-compressor": "除湿機 コンプレッサー",
    "joshitsuki-desiccant": "除湿機 デシカント",
    "joshitsuki-hybrid": "除湿機 ハイブリッド",
    "foot-warmer": "足温器 フットウォーマー",
    "denki-kettle": "電気ケトル",
    "denki-pot": "電気ポット",
    "usb-blanket-pd": "電気ブランケット USB PD対応",
    "sukima-tape-mado": "すきまテープ 窓 サッシ",
    "danetsu-curtain": "断熱カーテン 遮熱",
    "sukima-tape-hagaseru": "すきまテープ はがせる",
    "mobile-battery-usb-a": "モバイルバッテリー USB-A 2.4A PSE",
    "kashitsuki-citric": "加湿器 クエン酸 洗浄",
    "mado-vacuum": "窓用バキューム 結露",
    "ketsuro-wiper": "結露取り ワイパー 窓",
    "ketsuro-kyusui-tape": "結露 吸水テープ 窓",
    "suihanki": "炊飯器 5.5合",
    "aircon-filter-brush": "エアコン フィルター 掃除 ブラシ",
    "takujo-ih": "卓上IHコンロ",
    "cassette-konro": "カセットコンロ",
    "led-illumination": "LEDイルミネーション 室内 USB",
    "reizouko-shuno": "冷蔵庫 収納ケース",
    # 1月公開予定の下書き用（2026-12-08 準備。products.json に枠を足すまでは何も起きない）
    "touketsu-heater": "凍結防止ヒーター 水道管 サーモスタット",
    "desk-heater": "デスクヒーター パネル 足元",
    "non-fryer": "ノンフライヤー 電気",
    "printer-ink": "プリンター 年賀状",
    "benza-cover": "便座カバー 洗える",
}


def link(keyword):
    target = f"https://search.rakuten.co.jp/search/mall/{quote(keyword)}/"
    href = f"https://af.moshimo.com/af/c/click?a_id={A_ID}&{P}&url={quote(target, safe='')}"
    return (f'<a class="buy" href="{href}" rel="nofollow sponsored noopener" target="_blank" '
            f'referrerpolicy="no-referrer-when-downgrade">楽天市場で「{html.escape(keyword)}」を探す →</a>'
            f'<img src="https://i.moshimo.com/af/i/impression?a_id={A_ID}&{P}" width="1" height="1" style="border:none" alt="" loading="lazy">')


if __name__ == "__main__":
    p = Path(__file__).resolve().parent.parent / "content" / "products.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    n = 0
    for k, kw in KEYWORDS.items():
        if k in d and not d[k].get("html"):
            d[k]["html"] = link(kw); n += 1
    missing = [k for k in d if k != "_help" and not d[k].get("html")]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"filled {n}; still empty: {missing}")
