# 2026-12-08「LEDイルミネーションの電気代」 1枚 python3 render.py <出力フォルダ>
# 元ネタ：content/posts/led-illumination-denkidai.md（公開済み）の式・早見表・つけっぱなし表の値だけ（31円/kWh）。新しい数値は足さない
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","2026-11-11"))
import base
from base import AI
for a,b in [(".tag{display:inline-block;background:#5fd4e8",".tag{display:inline-block;background:#6ee7a0"),
            (".ac{color:#7fe3f2}",".ac{color:#b9f5cf}"),
            (".warn{background:#e8f8fb;border-left:12px solid #1aa6c0",".warn{background:#ecfdf3;border-left:12px solid #16a34a")]:
    assert a in base.CSS,a
    base.CSS=base.CSS.replace(a,b)
base.CSS+=(".foot{font-size:22px}.t td{padding:12px 8px;font-size:30px;text-align:center}.t th{padding:10px 6px;font-size:25px;line-height:1.3}"
           ".t td.h{font-weight:900}.hl{color:#15803d;font-weight:900}.f{font-size:27px;font-weight:900;text-align:center;margin-bottom:10px}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
rows=[("2W※","約0.4円","約9円","約37円"),("8W","約1.5円","約37円","約149円"),("16W","約3.0円","約74円","約298円")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td><td class=hl>{c}</td><td>{d}</td></tr>" for a,b,c,d in rows)
S=[f"""<div class=w><span class=tag>保存版｜クリスマスの電気代</span>
<h2 style="margin-top:28px;font-size:54px">LEDイルミネーション<br><span class=ac>12/1〜25点けて、いくら？</span></h2>
<div class=card style="margin-top:22px;padding:22px 30px"><div class=f>W数 ÷ 1000 × 点灯時間 × 日数 × 31円/kWh</div><table class=t>
<tr><th>消費電力</th><th>1日<br>（6時間）</th><th>12/1〜25<br>（6時間）</th><th>12/1〜25<br>（24時間）</th></tr>{tr}</table>
<p style="font-size:21px;color:#41507a;margin-top:8px;line-height:1.45">※2Wは計算用の仮の数字。8W・16Wは楽天市場の商品ページの表記例（2026/11/25確認）</p></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>W数はどこに書いてある？</div><div class=wd>仕様欄の「消費電力」。USB式で「5V ◯A」だけなら 5×A＝W数が目安</div></div>
<div class=foot>出典：QOLガジェット研究所「LEDイルミネーションの電気代」／単価は全国家庭電気製品公正取引協議会の目安（2022年7月）<br>使い方は取扱説明書に従う／AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
