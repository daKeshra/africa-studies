import urllib.request as u,urllib.parse as p,json,time,gzip,datetime
from pathlib import Path
countries=Path('africa.txt').read_text(encoding='utf-8-sig').strip().split('|')
def query(names):
 return 'AREA[LocationCountry]EXPANSION[None]("'+'" OR "'.join(names)+'")'
def get(**args):
 for i in range(5):
  try:
   with u.urlopen(u.Request('https://clinicaltrials.gov/api/v2/studies?'+p.urlencode(dict(countTotal='true',**args)),headers={'Accept-Encoding':'gzip'}),timeout=70) as r:
    return json.loads(gzip.decompress(r.read()) if r.headers.get('Content-Encoding')=='gzip' else r.read())
  except Exception as e:
   print(e,flush=True)
   if i==4:raise
   time.sleep(3+i*3)
if __name__=='__main__':
 args={'query.term':query(countries),'pageSize':1000,'fields':'NCTId,BriefTitle,Condition,StudyType,StartDate,LocationCountry,Phase,LeadSponsorClass,LeadSponsorName,EnrollmentCount,EnrollmentType,OverallStatus'}
 rows=[]
 while True:
  d=get(**args)
  if not rows:total=d['totalCount']
  for x in d['studies']:
   m=x['protocolSection'];id=m['identificationModule'];s=m['statusModule'];b=m['designModule'];l=m['sponsorCollaboratorsModule']['leadSponsor'];e=b.get('enrollmentInfo',{})
   cs=sorted(set(z.get('country','') for z in m.get('contactsLocationsModule',{}).get('locations',[]))&set(countries))
   rows.append([id['nctId'],id['briefTitle'],cs,s.get('startDateStruct',{}).get('date','')[:4],b.get('studyType','UNKNOWN'),s['overallStatus'],b.get('phases',[]),l.get('name','Unknown'),l.get('class','UNKNOWN'),e.get('count'),e.get('type','UNKNOWN'),m.get('conditionsModule',{}).get('conditions',[])])
  print(len(rows),total,flush=True)
  if not d.get('nextPageToken'):break
  args['pageToken']=d['nextPageToken']
 assert len(rows)==len(set(r[0] for r in rows))==total
 Path('records.json').write_text(json.dumps(rows),encoding='utf8')
 print(sum(not r[2] for r in rows),set(countries)-set(c for r in rows for c in r[2]))
