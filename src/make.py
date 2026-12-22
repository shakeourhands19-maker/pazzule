import json,shutil
T=open('/home/claude/src/app.html').read()
P={'hokkaido':('北海道 市町村パズル','北海道の179市町村を覚える白地図パズル。答え入りの地図で読み仮名も見られる学習モード、名前のカードをドラッグする選択肢モード、名前を打ち込む自由入力モードがあり、途中でも答え合わせできる。振興局ごとにも出題。地理の暗記、白地図クイズ。',dict(key='hkpz2',town=True,all='全道',unit='市町村',thing='市町村',ex='例：おたる／小樽市',max=40),'/home/claude/hk/data.json'),
'world':('世界の国パズル','世界201の国と地域の名前と首都を覚える白地図パズル。答え入りの地図を見る学習モード、カードをドラッグする選択肢モード、打ち込む自由入力モードがあり、途中でも答え合わせできる。地域ごとにも出題。地理の暗記、国名・首都クイズ。',dict(key='wdpz2',town=False,all='全世界',unit='か国',thing='国',ex='例：にほん／日本',max=90),'/home/claude/world/data.json')}
for k,(t,s,c,d) in P.items():
    o='/home/claude/pazzule/'+k
    open(o+'/index.html','w').write(T.replace('@@TITLE@@',t).replace('@@SEARCH@@',s).replace('@@CFG@@',json.dumps(c,ensure_ascii=False)))
    shutil.copy(d,o+'/data.json')
