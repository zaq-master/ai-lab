# 2026-12-21「布団乾燥機 使う前の6チェック」1枚。元ネタ：content/posts/futon-kansouki-denkidai.md「使う前に確認したい注意点（取扱説明書とNITEの資料より）」の表（11/28の電気代とは別の切り口）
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
recolor("#c3a6ff","#d4c0ff","#f4efff","#7c4dd6")
rows=[("1","電気毛布・あんかと同時に使わない","他の熱器具とは併用しない"),
      ("2","運転中と直後はふとんに入らない","やけど・低温やけどの原因に"),
      ("3","コンセントは単独で使う","延長コード・他の器具と併用しない（日立）"),
      ("4","フィルターを掃除する","目安：月1回程度〜2週間に1回程度"),
      ("5","寝具の耐熱温度を確認","機能性寝具は寝具メーカーに確認"),
      ("6","プラグを持って抜く","コードを引っぱると断線・発火の原因に")]
tr="".join(f"<tr><td class=h style='width:60px'>{a}</td><td class=h style='width:430px;text-align:left'>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>冬の寝る前｜布団乾燥機</span>
<h2 style="margin-top:28px;font-size:54px">布団乾燥機<br><span class=ac>使う前の6チェック</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>#</th><th>チェック</th><th>ポイント</th></tr>{tr}</table></div>
<div class=warn style="margin-top:14px;padding:12px 30px"><div class=wt>いちばん大事なのは取扱説明書</div><div class=wd>機種ごとに決まりが違うので、自分の機種の説明書で確認</div></div>
<div class=foot>出典：パナソニック・日立の取扱説明書、NITE（製品評価技術基盤機構）、QOLガジェット研究所「布団乾燥機の電気代は1回いくら？」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
