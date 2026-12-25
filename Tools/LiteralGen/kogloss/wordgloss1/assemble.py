# [2026-12-25] 시범 200 + 본작업 14,263 + 추가 323 → WordGlossKo, 빈칸 채움 목록 → GlossFill
import sys,json,re,os,sqlite3,collections;sys.path.insert(0,'tools')
from check_all import *
FIX={('G1946','Epicurean'):'에비구레오 학파의',('H3057','Judahite'):'여후디야',('H1056','of Baca'):'바카, 눈물',('G2654','to consume'):'소멸하다',('G3944','to pass by'):'지나가다',
('H7157','Kiriath-jearim'):'기럇여아림',('H7158','Kiriath-sannah'):'기럇 세벨, 기럇 산나',('H6367','Pi-hahiroth'):'비하히롯',
('H1186','Baal-meon'):'벧바알므온, 바알므온',('H1186','Beth'):'벧바알므온, 바알므온'}
G={}
for x in json.load(open('results/pilot200.json',encoding='utf-8')): G[x['strong'],x['en']]=(x['ko'],x['conf'],x['memo'] if x['conf']=='하' else '','pilot')
R,b=load(); assert not b
for n,(g,c,m) in R.items(): assert IDX[n] not in G; G[IDX[n]]=(g,c,m,'main')
X={k:tuple(v) for k,v in json.load(open('packets/extra_index.json')).items()}
for p in range(1,5):
    for l in open(f'results/extra/X{p:03d}.tsv',encoding='utf-8').read().splitlines():
        if l.strip():
            n,g,c,m=(l.split('\t')+['','',''])[:4]; a=X[n]; a=(a[0],re.sub(r':\d.*$','',a[1]))
            if a not in G: G[a]=(g.strip(),c.strip(),m.strip(),'extra')
for a,v in FIX.items(): assert a in G,a; G[a]=(v,*G[a][1:])
F={}
for l in open('tools/fill_gloss.tsv',encoding='utf-8'):
    x=l.rstrip('\n').split('\t'); g=re.sub(r':\d.*$','',x[6])
    if not g: assert x[4]=='H9033'; g='him'
    F[int(x[0])]=(x[4],g)
o=sqlite3.connect('file:src/OriginalText.sqlite?mode=ro',uri=True);miss=collections.Counter();n=0;used=set()
for rid,s,g in o.execute('select rowid,strong_code,gloss_en from original_words'):
    if not g: assert F[rid][0]==s; g=F[rid][1]
    n+=1
    if (s,g) in G: used.add((s,g))
    else: miss[s,g]+=1
print('사전',len(G),'원어 단어',n,'뜻 없는 단어',sum(miss.values()),miss.most_common(5),'안 쓰인 항목',len(set(G)-used))
print(collections.Counter(v[1] for v in G.values()),collections.Counter(v[3] for v in G.values()),'최장',max(len(v[0]) for v in G.values()))
p='results/kogloss_v2.sqlite'
if os.path.exists(p): os.remove(p)
d=sqlite3.connect(p)
d.execute('create table WordGlossKo(strong_code text not null,gloss_en text not null,gloss_ko text not null,confidence text not null,memo text not null,primary key(strong_code,gloss_en)) without rowid')
d.executemany('insert into WordGlossKo values(?,?,?,?,?)',[(*k,v[0],v[1],v[2]) for k,v in sorted(G.items())])
d.execute('create table GlossFill(original_rowid integer primary key,strong_code text not null,gloss_en text not null)')
d.executemany('insert into GlossFill values(?,?,?)',[(k,*v) for k,v in sorted(F.items())])
d.commit();print(d.execute('pragma integrity_check').fetchone(),os.path.getsize(p))
for r in((1,1,4),(9,4,1),(11,20,1),(43,3,16)):
    print(r,' '.join(f"{t}={G.get((s,g or F[rid][1]),('?',))[0]}" for rid,t,s,g in o.execute('select rowid,original_text,strong_code,gloss_en from original_words where book_id=? and chapter=? and verse=? order by word_order,rowid',r)))
