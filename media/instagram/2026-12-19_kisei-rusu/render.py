# 2026-12-19「帰省前の消し忘れ 5チェック」1枚。元ネタ：content/posts/kisei-rusu-smartplug.md（12/8公開）の「出発前の5つのチェック（早見表）」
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

recolor("#86efac","#bbf7d0","#effdf3","#16a34a")
rows=[("1","暖房器具のプラグを抜いた","手で抜く。スマートプラグにはつながない"),
      ("2","照明・充電器をスマートプラグに","外出先からオン・オフできる機種か確認"),
      ("3","エアコンをスマートリモコンに登録","家にいるうちにアプリでオフを試す"),
      ("4","Wi-Fi（2.4GHz）とアプリを確認","調べた機種はどれも2.4GHzのみ対応"),
      ("5","着く前に1回スマホで確認","ネットや停電で操作できない場合もある")]
tr="".join(f"<tr><td class=h style='width:60px'>{a}</td><td class=h style='width:400px;text-align:left'>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>帰省前｜消し忘れをスマホで確認</span>
<h2 style="margin-top:28px;font-size:54px">家を空ける前の<br><span class=ac>5つのチェック</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>#</th><th>チェック</th><th>ポイント</th></tr>{tr}</table></div>
<div class=warn style="margin-top:14px;padding:12px 30px"><div class=wt>スマート家電は「補助」</div><div class=wd>出発前に自分の目で消す・抜くが先。暖房器具を外から遠隔でオンにはしない</div></div>
<div class=foot>出典：SwitchBot・TP-Link（Tapo）・Nature 各公式ページ、QOLガジェット研究所「帰省中の電気の消し忘れをスマホで確認」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
