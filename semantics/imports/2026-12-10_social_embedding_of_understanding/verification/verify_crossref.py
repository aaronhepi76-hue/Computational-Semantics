from __future__ import annotations
import json,re,time,unicodedata,html
from pathlib import Path
from difflib import SequenceMatcher
import requests
ROOT=Path('/tmp/social-understanding'); OUT=ROOT/'sources/crossref';OUT.mkdir(parents=True,exist_ok=True)
rows=[]
for line in (ROOT/'curated_sources.txt').read_text().splitlines():
 if line.strip():
  key,title,year,domain=line.split('|');rows.append(dict(key=key,title=title,year=int(year),domain=domain))
def norm(s):
 s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]+',' ',s).strip()
def year(m):
 for k in ('published-print','published','issued','published-online'):
  try:return m[k]['date-parts'][0][0]
  except Exception:pass
 return None
s=requests.Session();s.headers['User-Agent']='SocialUnderstandingReview/1.0 (academic metadata verification)'
summary=[]
for i,row in enumerate(rows,1):
 try:
  r=s.get('https://api.crossref.org/works',params={'query.bibliographic':row['title'],'rows':5},timeout=45);r.raise_for_status();items=r.json()['message']['items']
  cand=[]
  for m in items:
   t=' '.join((m.get('title') or [])+(m.get('subtitle') or []));score=SequenceMatcher(None,norm(row['title']),norm(t)).ratio();cand.append((score,m))
  cand.sort(key=lambda x:x[0],reverse=True)
  if not cand:raise ValueError('no candidates')
  score,m=cand[0]; rec={'query':row,'match_score':score,'status':'title_match' if score>=.94 else 'needs_review','crossref':m,'alternatives':[{'score':sc,'title':mm.get('title'),'DOI':mm.get('DOI')} for sc,mm in cand[1:]]}
  (OUT/(row['key']+'.json')).write_text(json.dumps(rec,indent=2,ensure_ascii=False))
  summary.append({'key':row['key'],'query_title':row['title'],'query_year':row['year'],'match_title':' '.join(m.get('title') or []),'match_year':year(m),'score':round(score,3),'status':rec['status'],'year_difference':None if year(m) is None else year(m)-row['year'],'doi':m.get('DOI'),'authors':[a.get('family') for a in m.get('author',[])],'abstract_present':bool(m.get('abstract'))})
 except Exception as e:summary.append({'key':row['key'],'query_title':row['title'],'query_year':row['year'],'status':'error','error':type(e).__name__+': '+str(e)})
 if i%20==0:print('processed',i)
 time.sleep(.12)
(ROOT/'sources/crossref_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
print('total',len(summary),'title matches',sum(x['status']=='title_match' for x in summary),'needs review',sum(x['status']=='needs_review' for x in summary),'errors',sum(x['status']=='error' for x in summary))
for x in summary:
 if x['status']!='title_match' or x.get('year_difference') not in (None,0):print(json.dumps(x,ensure_ascii=False))
