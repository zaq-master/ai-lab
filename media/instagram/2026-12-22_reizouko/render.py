# 2026-12-22「冷蔵庫の使い方で変わる年間の電気代」1枚。元ネタ：content/posts/reizouko-tsumekomi-denkidai.md（12/21公開）の早見表（資源エネルギー庁の数値×31円/kWh）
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
base.CSS+=(".foot{font-size:22px}.t td{padding:9px 10px;font-size:26px;line-height:1.36;text-align:left}.t th{padding:10px 6px;font-size:26px}"
           ".t td.h{font-weight:900;text-align:center}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#7dd3fc","#bae6fd","#eff8ff","#0284c7")
rows=[("設定温度を「強」→「中」","約1,913円"),("壁から間隔をあけて設置","約1,397円"),
      ("詰め込みすぎない（半分に）","約1,359円"),("無駄な開け閉めをしない","約322円"),("開けている時間を短く","約189円")]
tr="".join(f"<tr><td class=h style='text-align:left'>{a}</td><td class=h style='text-align:right'>{b}</td></tr>" for a,b in rows)
S=[f"""<div class=w><span class=tag>年末の買いだめ前に｜冷蔵庫</span>
<h2 style="margin-top:28px;font-size:54px">詰め込みすぎると<br><span class=ac>年 約1,359円の差</span></h2>
<div class=card style="margin-top:20px;padding:16px 26px"><table class=t>
<tr><th>見直すこと</th><th>年間の電気代の差</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:6px">資源エネルギー庁が示す年間の省エネ量（kWh）×31円/kWhで計算。比べる条件は記事に記載</div></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>まず冷気の通り道をふさがない</div><div class=wd>吹き出し口の前を空け、食品の間にすき間を（パナソニックの案内）</div></div>
<div class=foot>出典：資源エネルギー庁省エネポータル「キッチン」、パナソニック公式、単価31円/kWh：全国家庭電気製品公正取引協議会の目安単価、QOLガジェット研究所「冷蔵庫の詰め込みすぎで電気代はいくら変わる？」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
