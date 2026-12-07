# 2026-12-29「サーキュレーター併用の電気代」1枚。元ネタ：content/posts/circulator-danbou-denkidai.md（公開済み）の計算例の表と置き方の表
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

recolor("#93c5fd","#bfdbfe","#eff6ff","#2563eb")
rows=[("10W","約0.31円","約2.5円","約74円"),("20W","約0.62円","約5.0円","約149円"),("30W","約0.93円","約7.4円","約223円"),("40W","約1.2円","約9.9円","約298円")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td><td>{c}</td><td class=h>{d}</td></tr>" for a,b,c,d in rows)
S=[f"""<div class=w><span class=tag>暖房＋サーキュレーター｜電気代</span>
<h2 style="margin-top:28px;font-size:54px">サーキュレーターを足すと<br><span class=ac>1ヶ月 約74〜298円</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>消費電力（例）</th><th>1時間</th><th>1日8時間</th><th>8時間×30日</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">W数は計算用の例で、特定の製品の値ではありません。同じ風量で連続運転した場合（31円/kWh）</div></div>
<div class=card style="margin-top:16px;padding:14px 26px;font-size:28px;line-height:1.5">🌀 置き方の目安：<b>上向き（天井方向）</b>に風を送り、たまった暖かい空気を混ぜる。体に直接風が当たらない向きに</div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>効果は家ごとに違う</div><div class=wd>温度計を足元と顔の高さに置き、使う前と後で比べるのが確実</div></div>
<div class=foot>出典：QOLガジェット研究所「サーキュレーターを暖房と使うと電気代は？」、単価31円/kWh：全国家庭電気製品公正取引協議会の目安単価<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
