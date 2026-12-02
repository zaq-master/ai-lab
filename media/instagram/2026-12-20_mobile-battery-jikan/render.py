# 2026-12-20「モバイルバッテリーで何時間もつ？」1枚。元ネタ：content/posts/mobile-battery-jikan-calculator.md の早見表②（容量×W数→使える時間）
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
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 8px;font-size:28px;line-height:1.38;text-align:center}.t th{padding:10px 6px;font-size:26px}"
           ".t td.h{font-weight:900}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE

recolor("#fcd34d","#fde68a","#fffbeb","#d97706")
rows=[("5,000","3.0〜3.5","1.5〜1.8","0.8〜0.9"),("10,000","6.0〜7.0","3.0〜3.5","1.5〜1.8"),
      ("20,000","12.0〜14.0","6.0〜7.0","3.0〜3.5"),("27,000","16.2〜18.9","8.1〜9.5","4.1〜4.7")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a,b,c,d in rows)
S=[f"""<div class=w><span class=tag>冬のお出かけ｜電熱ベストなど</span>
<h2 style="margin-top:28px;font-size:54px">モバイルバッテリーで<br><span class=ac>何時間もつ？</span></h2>
<div class=card style="margin-top:20px;padding:16px 26px"><table class=t>
<tr><th>容量（mAh）</th><th>5W</th><th>10W</th><th>20W</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:6px">単位：時間（目安）。使える電力＝容量×60〜70％×5V÷1000（MCPC資料）で計算。W数は例</div></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>使える時間 ＝ 使える電力(Wh) ÷ 機器のW数</div><div class=wd>W数は取扱説明書・商品ページで確認。寒い屋外では短くなることがある</div></div>
<div class=foot>出典：MCPC「モバイルバッテリーの容量について」、QOLガジェット研究所「モバイルバッテリーで何時間もつ？計算ツール」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
