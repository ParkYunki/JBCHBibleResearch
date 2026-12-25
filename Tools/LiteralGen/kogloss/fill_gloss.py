# [2026-12-25] original_words.gloss_en 빈칸을 STEPBible 원본의 Expanded Strong tags에서 찾는다. DB는 읽기만 한다.
import sys,re,os,sqlite3,collections,unicodedata
sys.path.insert(0,'Tools/LiteralGen/origfill'); import step_parse
norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if '\u05d0'<=c<='\u05ea')
def gl(col,num):
    r=[]
    for t in re.findall(r'\{?(H\d{4}[A-Za-z]?)=([^=]*)=([^{}\\/]*(?:/(?!H\d{4})[^{}\\/]*)*)',col):
        if t[0][:5]==num:
            g=t[2]
            if g.startswith(':'): g=g.split('»',1)[1].split(':')[0] if '»' in g else g[1:].strip()
            else: g=g.split('»')[0]
            r.append(g.split('@')[0].strip())
    return r
S=step_parse.load('BibleSources/STEPBible')
d=sqlite3.connect('file:JBCHBibleResearch/Resources/OriginalText.sqlite?mode=ro&immutable=1',uri=True)
V=collections.defaultdict(list)
for r in d.execute('select rowid,book_id,chapter,verse,original_text,strong_code,gloss_en from original_words where book_id<40 order by book_id,chapter,verse,word_order,rowid'): V[r[1:4]].append(r)
C=collections.Counter();bad=collections.Counter();out=[]
for k,w in V.items():
    P=collections.defaultdict(list)
    for x in S.get(k,[]):
        c=x['line'].split('\t');col=next((z for z in reversed(c) if re.search(r'H\d{4}[A-Za-z]?=',z)),'')
        for n in {t[:5] for t in re.findall(r'H\d{4}[A-Za-z]?(?==)',col)}:
            q=gl(col,n)
            if q: P[norm(x['orig']),n].append(q[0])
    seen=collections.Counter()
    for r in w:
        key=(norm(r[4]),r[5]);q=P.get(key);i=seen[key];seen[key]+=1
        g=None if not q else (q[i] if i<len(q) else (q[0] if len(set(q))==1 else None))
        if r[6]:
            C['있음/'+('못찾음' if g is None else '같음' if g==r[6] else '다름')]+=1
            if g is not None and g!=r[6]: bad[r[6],g]+=1
        else:
            C['빈칸/'+('못찾음' if not g else '찾음')]+=1; out.append((r[0],*k,r[5],r[4],g or ''))
print(C);print(bad.most_common(25))
with open('Tools/LiteralGen/kogloss/fill_gloss.tsv','w',encoding='utf-8') as f:
    for x in out: f.write('\t'.join(map(str,x))+'\n')
print([x for x in out if not x[-1]][:15])
