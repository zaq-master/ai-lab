# 2026-12-28「スマートリモコンとスマートプラグ、どっち？」1枚。元ネタ：content/posts/smart-remote-guide.md（公開済み）の「家電別：どっちが向いている？」表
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
base.CSS+=".t td.n{white-space:nowrap;font-size:25px}.t td.m{font-size:26px}"
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#c4b5fd","#ddd6fe","#f5f3ff","#7c3aed")
rows=[("エアコン","スマートリモコン","温度・モードまで"),("テレビ","スマートリモコン","電源・チャンネル・音量"),("リモコン付きの照明","スマートリモコン","明るさの段階も（製品による）"),("スイッチだけの照明","スマートプラグ","コンセント側で入切"),("扇風機・サーキュレーター（リモコン付き）","スマートリモコン","風量・首振りも登録")]
tr="".join(f"<tr><td class=l>{a}</td><td class='h n'>{b}</td><td class='l m'>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>スマホで家電を操作｜どっちを買う？</span>
<h2 style="margin-top:28px;font-size:52px">スマートリモコンと<br><span class=ac>スマートプラグ</span>の分け方</h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>家電</th><th>向いているもの</th><th>ひとこと</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">リモコン＝赤外線で細かく操作／プラグ＝電気を流す・止める（オン・オフのみ）</div></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>ヒーター・電気毛布など発熱する家電は</div><div class=wd>どちらでも外出先からの操作は避ける。遠隔操作してよいかは取扱説明書で確認</div></div>
<div class=foot>出典：QOLガジェット研究所「スマートリモコンの選び方」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
