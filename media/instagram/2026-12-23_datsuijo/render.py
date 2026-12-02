# 2026-12-23「お風呂前の脱衣所ヒーター、1回いくら？」1枚。元ネタ：content/posts/heater-denkidai-hikaku.md（公開済み）の「脱衣所で1回15〜30分だけ使う場合」の表（W数は計算用の例・31円/kWh）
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
           ".t td.h{font-weight:900}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#fdba74","#fed7aa","#fff7ed","#ea580c")
rows=[("600W","約4.7円","約9.3円","約140円"),("1200W","約9.3円","約18.6円","約279円")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td><td>{c}</td><td class=h>{d}</td></tr>" for a,b,c,d in rows)
S=[f"""<div class=w><span class=tag>お風呂の前に｜脱衣所の暖房</span>
<h2 style="margin-top:28px;font-size:54px">脱衣所ヒーター<br><span class=ac>1回15分で約4.7円〜</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>消費電力（例）</th><th>1回15分</th><th>1回30分</th><th>毎日15分×30日</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">計算式：W÷1000×時間×31円/kWh。600W・1200Wは計算用の例で、特定の製品の値ではありません。表示の消費電力で通電し続けた場合の目安</div></div>
<div class=card style="margin-top:16px;padding:14px 26px;font-size:28px;line-height:1.5">👨‍👩‍👧 家族で入浴時間がずれて1日に何回も使うなら、<b>回数分を掛け算</b></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>脱衣所で使えるかは製品ごとに違う</div><div class=wd>水しぶき・湿気がある場所。取扱説明書の設置場所の注意を必ず確認</div></div>
<div class=foot>出典：QOLガジェット研究所「暖房器具の電気代 比較ツール」、単価31円/kWh：全国家庭電気製品公正取引協議会の目安単価<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
