# 2026-12-14「電気毛布と湯たんぽ、1晩いくら？」1枚。元ネタ：content/posts/yutanpo-vs-denki-blanket.md（12/14公開）の1晩の早見表（メーカー公表値・31円/kWh）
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
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 10px;font-size:26px;line-height:1.38;text-align:left}.t th{padding:10px 6px;font-size:26px}"
           ".t td.h{font-weight:900}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE

recolor("#fdba74","#fed7aa","#fff4ea","#ea580c")
rows=[("充電式湯たんぽ","1回の蓄熱 約0.05〜0.09kWh","約1.5〜2.8円"),
      ("電気毛布","「弱」〜「適温」8時間 約0.10〜0.24kWh","約3.2〜7.4円"),
      ("お湯の湯たんぽ","2.3Lをケトルで沸かす 約0.24〜0.25kWh","約7.6〜7.7円")]
tr="".join(f"<tr><td class=h style='width:250px'>{a}</td><td>{b}</td><td class=h style='width:210px'>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>寝るときの暖房｜メーカー公表値で計算</span>
<h2 style="margin-top:28px;font-size:54px">電気毛布と湯たんぽ<br><span class=ac>1晩いくら？</span></h2>
<div class=card style="margin-top:22px;padding:18px 26px"><table class=t>
<tr><th>暖房</th><th>1晩の電力量（公表値から）</th><th>31円/kWhなら</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>自分の単価で出すには</div><div class=wd>1晩のkWh × 検針票の単価。お湯と充電式は時間とともに冷め、電気毛布は温度を保ちます</div></div>
<div class=foot>出典：山善・スリーアップ・アイリスオーヤマ・象印・タイガーの公表値、QOLガジェット研究所「電気毛布と湯たんぽ 1晩いくら？」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
