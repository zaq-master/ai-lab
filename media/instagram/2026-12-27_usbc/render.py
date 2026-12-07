# 2026-12-27「65W充電器でも、2台同時だとPC側は45W」1枚。元ネタ：content/posts/usb-c-charger-guide.md（公開済み）の機器別目安表と、エレコム MPA-ACCP4465BK の公式配分（記事の表のとおり）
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
recolor("#86efac","#bbf7d0","#f0fdf4","#16a34a")
rows=[("スマホ","20〜30W"),("タブレット","30〜45W"),("薄型ノートPC","45〜65W"),("高性能ノートPC","65〜100W以上")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td></tr>" for a,b in rows)
S=[f"""<div class=w><span class=tag>帰省・旅行の充電器｜1台にまとめる前に</span>
<h2 style="margin-top:28px;font-size:52px">「65W」充電器でも<br><span class=ac>2台同時だとPC側45W</span>の例</h2>
<div class=card style="margin-top:20px;padding:16px 26px;font-size:28px;line-height:1.5">例：エレコム MPA-ACCP4465BK（65W）<br>USB-C 2つ同時 → <b>45W＋20W</b>（合計65W）<div style="font-size:22px;margin-top:6px">製品ごとに配分は違う。メーカー公式の配分表で確認</div></div>
<div class=card style="margin-top:16px;padding:16px 22px"><table class=t>
<tr><th>機器の例</th><th>目安の出力</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>見るのは3つ</div><div class=wd>USB PD対応／ポートごとの配分表／ケーブルの対応W数（60W・100W）</div></div>
<div class=foot>出典：QOLガジェット研究所「USB-C充電器は何W必要？」、エレコム公式の製品仕様<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
