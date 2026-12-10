from __future__ import annotations
import json,re,time,unicodedata
from pathlib import Path
from difflib import SequenceMatcher
import requests
ROOT=Path('/tmp/social-understanding'); OUT=ROOT/'sources/openalex';OUT.mkdir(parents=True,exist_ok=True)
rows=[]
for line in (ROOT/'curated_sources.txt').read_text().splitlines():
 if not line.strip():continue
 key,title,year,domain=line.split('|');rows.append(dict(key=key,title=title,year=int(year),domain=domain))
def norm(s):
 s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
 return re.sub(r'[^a-z0-9]+',' ',s).strip()
def abstract(inv):
 if not inv:return None
 a=[]
 for w,ps in inv.items():
  for p in ps:a.append((p,w))
 return ' '.join(w for p,w in sorted(a))
def slim(w):
 return {'id':w.get('id'),'doi':w.get('doi'),'title':w.get('title'),'display_name':w.get('display_name'),'publication_year':w.get('publication_year'),'authors':[a.get('author',{}).get('display_name') for a in w.get('authorships',[])],'type':w.get('type'),'primary_location':w.get('primary_location'),'best_oa_location':w.get('best_oa_location'),'open_access':w.get('open_access'),'abstract':abstract(w.get('abstract_inverted_index')),'is_retracted':w.get('is_retracted')}
s=requests.Session();s.headers['User-Agent']='SocialUnderstandingReview/1.0 (academic metadata verification)'
summary=[]
for i,row in enumerate(rows,1):
 key,title,year=row['key'],row['title'],row['year']
 try:
  r=s.get('https://api.openalex.org/works',params={'search':title,'per-page':5},timeout=45);r.raise_for_status();works=r.json()['results']
  cand=[]
  for w in works:
   score=SequenceMatcher(None,norm(title),norm(w.get('title') or w.get('display_name'))).ratio()
   cand.append((score,w))
  cand.sort(key=lambda x:x[0],reverse=True)
  if not cand:raise ValueError('no candidates')
  score,w=cand[0]; rec={'query':row,'match_score':score,'status':'title_match' if score>=.94 else 'needs_review','openalex':slim(w),'alternatives':[{'score':sc,'title':ww.get('title'),'year':ww.get('publication_year'),'doi':ww.get('doi')} for sc,ww in cand[1:]]}
  (OUT/(key+'.json')).write_text(json.dumps(rec,indent=2,ensure_ascii=False))
  summary.append({'key':key,'query_title':title,'query_year':year,'match_title':w.get('title'),'match_year':w.get('publication_year'),'score':round(score,3),'status':rec['status'],'year_difference':None if not w.get('publication_year') else w.get('publication_year')-year,'doi':w.get('doi'),'authors':rec['openalex']['authors'],'abstract_present':bool(rec['openalex']['abstract'])})
 except Exception as e:
  summary.append({'key':key,'query_title':title,'query_year':year,'status':'error','error':type(e).__name__+': '+str(e)})
 if i%20==0:print('processed',i)
 time.sleep(.08)
(ROOT/'sources/verification_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
print('total',len(summary),'title matches',sum(x['status']=='title_match' for x in summary),'needs review',sum(x['status']=='needs_review' for x in summary),'errors',sum(x['status']=='error' for x in summary))
for x in summary:
 if x['status']!='title_match' or (x.get('year_difference') not in (None,0)):
  print(json.dumps(x,ensure_ascii=False))
