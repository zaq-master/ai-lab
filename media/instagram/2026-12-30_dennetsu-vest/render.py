# 2026-12-30「電熱ベストは10000mAhで何時間？」1枚。元ネタ：content/posts/dennetsu-vest-battery-jikan-denkidai.md（公開済み）の早見表・充電1回の電気代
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

recolor("#fca5a5","#fecaca","#fef2f2","#dc2626")
rows=[("5W","6.0〜7.0時間","12.0〜14.0時間"),("7.5W","4.0〜4.7時間","8.0〜9.3時間"),("10W","3.0〜3.5時間","6.0〜7.0時間"),("15W","2.0〜2.3時間","4.0〜4.7時間")]
tr="".join(f"<tr><td class=h>{a}</td><td class=h>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>初詣・帰省の外出に｜電熱ベスト</span>
<h2 style="margin-top:28px;font-size:54px">10000mAhで<br><span class=ac>10Wなら約3〜3.5時間</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>ベストの消費電力</th><th>10000mAh</th><th>20000mAh</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">10000mAhで実際に使えるのは約30〜35Wh（5V出力・電池容量の60〜70%）として計算した目安</div></div>
<div class=card style="margin-top:16px;padding:14px 26px;font-size:28px;line-height:1.5">🔋 10000mAhを満充電する電気代は<b>約1.7円</b>（ロス1.5倍で計算・31円/kWh）</div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>使えるバッテリーは説明書で確認</div><div class=wd>「5V出力のUSB」「専用バッテリーのみ」など指定あり。PSEマークも確認</div></div>
<div class=foot>出典：QOLガジェット研究所「電熱ベストはモバイルバッテリーで何時間もつ？」、MCPC資料、目安単価31円/kWh<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
