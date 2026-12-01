# 2026-12-16「寒いとスマホの電池が減るのはなぜ？」1枚。元ネタ：content/posts/smartphone-samusa-battery.md（12/16公開）の動作温度の早見表と「寒い日にできること」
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

recolor("#c4b5fd","#ddd6fe","#f4f0ff","#7c3aed")
rows=[("Apple（iPhone）","0〜35℃","電池の減りが一時的に早くなる・電源が切れることがある"),
      ("Google（Pixel 9a）","0〜35℃","スマホが0℃を下回ると突然シャットダウンすることがある"),
      ("シャープ（AQUOS sense8）","5〜35℃","極端に低温だとカメラが使えない場合がある")]
tr="".join(f"<tr><td class=h style='width:300px'>{a}</td><td class=h style='width:150px'>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>冬のスマホ｜メーカー公式の動作温度</span>
<h2 style="margin-top:28px;font-size:54px">寒いとスマホの電池が<br><span class=ac>急に減るのはなぜ？</span></h2>
<div class=card style="margin-top:22px;padding:18px 26px"><table class=t>
<tr><th>メーカー</th><th>温度の目安</th><th>寒いと起こりうること</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>寒い日にできること</div><div class=wd>暖かい場所に戻れば駆動時間も戻る（Apple）。冷え切ったら徐々に温める（Pixel）。充電は使ってよい温度の場所で</div></div>
<div class=foot>出典：Apple サポート・Google Pixel ヘルプ・シャープ取扱説明書、QOLガジェット研究所「寒いとスマホの電池が減るのはなぜ？」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
