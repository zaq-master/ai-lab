# 2026-12-26「こたつ、1時間いくら？」1枚。元ネタ：content/posts/denki-moufu-kotatsu-denkidai-telework.md（公開済み）の「こたつの電気代は1時間いくら？（強運転＝上限の目安）」表（W数は計算用の例・31円/kWh）
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","2026-11-11"))
import base
from base import AI
def recolor(tag,ac,wbg,wb):
    for a,b in [(".tag{display:inline-block;background:#5fd4e8",".tag{display:inline-block;background:"+tag),
                (".ac{color:#7fe3f2}",".ac{color:"+ac+"}"),
                (".warn{background:#e8f8fb;border-left:12px solid #1aa6c0",".warn{background:"+wbg+";border-left:12px solid "+wb)]:
        assert a in base.CSS,a
        base.CSS=base.CSS.replace(a,b)
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 8px;font-size:28px;line-height:1.36;text-align:center}.t th{padding:10px 6px;font-size:25px}"
           ".t td.h{font-weight:900}.t td.l{text-align:left}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#fcd34d","#fde68a","#fffbeb","#d97706")
rows=[("600W","約19円","約74円","約2,232円"),("500W","約16円","約62円","約1,860円"),("300W","約9円","約37円","約1,116円"),("150W","約5円","約19円","約558円")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td><td>{c}</td><td class=h>{d}</td></tr>" for a,b,c,d in rows)
S=[f"""<div class=w><span class=tag>年末年始のこたつ｜電気代</span>
<h2 style="margin-top:28px;font-size:54px">こたつ1時間<br><span class=ac>強運転でも約5〜19円</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>ヒーター（例）</th><th>1時間</th><th>1日4時間</th><th>4時間×30日</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">W数は計算用の例で、特定の製品の値ではありません。最大W数で通電し続けた場合の上限（31円/kWh）</div></div>
<div class=card style="margin-top:16px;padding:14px 26px;font-size:28px;line-height:1.5">🌡️ 弱運転や、温まってヒーターが止まっている時間は電気を使わないので、<b>実際は表の値以下</b></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>自分のこたつのW数は本体ラベルで</div><div class=wd>取扱説明書や本体ラベルの「消費電力」を見て、W÷1000×時間×31円で計算</div></div>
<div class=foot>出典：QOLガジェット研究所「電気毛布・こたつの電気代は1時間いくら？」、単価31円/kWh：全国家庭電気製品公正取引協議会の目安単価<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
