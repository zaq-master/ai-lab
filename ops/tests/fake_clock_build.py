# 時計をずらしてビルドする予行用（作業用コピーで使う。本番では使わない）: python3 ops/tests/fake_clock_build.py 2026-12-26T10:05
# 注意：T は D で作り直すこと（素の datetime のままだと build.py の isinstance 判定で「日付だけ」扱いになり、期限を早く過ぎたと誤判定する）
import sys, datetime, runpy
T=datetime.datetime.fromisoformat(sys.argv[1])
class D(datetime.datetime):
    @classmethod
    def now(cls, tz=None):
        r=T.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=9)))
        return r.astimezone(tz) if tz else r.replace(tzinfo=None)
datetime.datetime=D
T=D(*T.timetuple()[:6])
sys.argv=['build.py']; runpy.run_path('build.py', run_name='__main__')
