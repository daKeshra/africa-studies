import sqlite3,json,csv
from pathlib import Path
data=json.loads(Path('records.json').read_text())
meta=json.loads(Path('meta.json').read_text())
db=sqlite3.connect(':memory:')
db.executescript(Path('analysis.sql').read_text(encoding='utf-8-sig'))
db.executemany('insert into countries values (?,?)',[(c,int(c in meta['low'])) for c in meta['countries']])
for id,title,cs,y,t,status,ph,sponsor,cls,n,et,conditions in data:
 assert cs and all(c in meta['countries'] for c in cs)
 db.execute('insert into studies values(?,?,?,?,?,?,?,?)',(id,y,t,status,sponsor,cls,n,et))
 db.executemany('insert into sites values (?,?)',[(id,c) for c in cs])
for view in ['country_counts','annual','summary']:
 q=db.execute('select * from '+view)
 rows=q.fetchall()
 if view=='country_counts':
  assert len(rows)==54
  for c,low,n in rows:assert meta['counts'].get(c,0)==n,(c,n)
 print(view,rows[:4])
 with open(view+'.csv','w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow([x[0] for x in q.description]);w.writerows(rows)
source=Path('template.html').read_text(encoding='utf-8-sig')
Path('index.html').write_text(source.replace('/*DATA*/',json.dumps([meta,data],separators=(',',':')).replace('<',r'\u003c')),encoding='utf8')
