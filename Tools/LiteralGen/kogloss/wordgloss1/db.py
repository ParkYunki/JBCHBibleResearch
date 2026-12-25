import sqlite3,shutil,os,collections
S='../kogloss/src/';os.makedirs('db',exist_ok=True)
for n in('OriginalText','Literal_ko'): shutil.copy(S+n+'.sqlite','db/'+n+'.sqlite')
K=sqlite3.connect('file:../kogloss/results/kogloss_v2.sqlite?mode=ro',uri=True)
fill=K.execute('select original_rowid,strong_code,gloss_en from GlossFill').fetchall()
o=sqlite3.connect('db/OriginalText.sqlite');c=o.cursor();n=0
for r,s,g in fill:
    c.execute("update original_words set gloss_en=? where rowid=? and strong_code=? and gloss_en=''",(g,r,s));assert c.rowcount==1;n+=1
o.commit()
l=sqlite3.connect('db/Literal_ko.sqlite')
l.execute('CREATE TABLE WordGloss (strong_code TEXT NOT NULL, gloss_en TEXT NOT NULL, gloss TEXT NOT NULL, PRIMARY KEY(strong_code, gloss_en)) WITHOUT ROWID')
l.executemany('insert into WordGloss values(?,?,?)',K.execute('select strong_code,gloss_en,gloss_ko from WordGlossKo order by 1,2'));l.commit();l.close();o.close()
# 대조
for f in('OriginalText','Literal_ko'):
    a=sqlite3.connect('file:%s%s.sqlite?mode=ro'%(S,f),uri=True);b=sqlite3.connect('file:db/%s.sqlite?mode=ro'%f,uri=True)
    print(f,b.execute('pragma integrity_check').fetchone(),b.execute('pragma journal_mode').fetchone(),os.path.getsize(S+f+'.sqlite'),os.path.getsize('db/'+f+'.sqlite'))
    for (t,) in a.execute("select name from sqlite_master where type='table'"):
        if t=='original_words':
            d=0;other=0
            for x,y in zip(a.execute('select rowid,* from original_words order by rowid'),b.execute('select rowid,* from original_words order by rowid')):
                if x!=y:
                    d+=1; other+= not(x[9]=='' and y[9]!='' and x[:9]==y[:9] and x[10:]==y[10:])
            print(t,'바뀐 행',d,'뜻 외 변경',other,'남은 빈칸',b.execute("select count(*) from original_words where gloss_en=''").fetchone())
        else: print(t,a.execute(f'select * from "{t}"').fetchall()==b.execute(f'select * from "{t}"').fetchall())
b.execute("attach 'file:db/OriginalText.sqlite?mode=ro' as o")
print('뜻 없는 단어',b.execute('select count(*) from o.original_words w left join WordGloss g on g.strong_code=w.strong_code and g.gloss_en=w.gloss_en where g.gloss is null').fetchone(),'|포함',b.execute("select count(*) from o.original_words where strong_code like '%|%'").fetchone(),b.execute('select count(*) from WordGloss').fetchone())
