import json,re,time,unicodedata
from pathlib import Path
from difflib import SequenceMatcher
import requests
R=Path('/tmp/social-understanding');O=R/'sources/crossref'
def norm(s):
 s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]+',' ',s).strip()
s=requests.Session();s.headers['User-Agent']='SocialUnderstandingReview/1.0'
summary=[]
for line in (R/'curated_sources.txt').read_text().splitlines():
 key,title,year,domain=line.split('|');p=O/(key+'.json')
 if p.exists():continue
 try:
  r=s.get('https://api.crossref.org/works',params={'query.bibliographic':title,'rows':5},timeout=45);r.raise_for_status();items=r.json()['message']['items'];c=[]
  for m in items:
   t=' '.join((m.get('title') or [])+(m.get('subtitle') or []));c.append((SequenceMatcher(None,norm(title),norm(t)).ratio(),m))
  c.sort(key=lambda x:x[0],reverse=True);score,m=c[0];q={'key':key,'title':title,'year':int(year),'domain':domain};rec={'query':q,'match_score':score,'status':'title_match' if score>=.94 else 'needs_review','crossref':m,'alternatives':[{'score':sc,'title':mm.get('title'),'DOI':mm.get('DOI')} for sc,mm in c[1:]]};p.write_text(json.dumps(rec,indent=2,ensure_ascii=False));summary.append({'key':key,'score':round(score,3),'status':rec['status'],'match_title':m.get('title'),'doi':m.get('DOI')})
 except Exception as e:summary.append({'key':key,'status':'error','error':str(e)})
 time.sleep(.12)
print(json.dumps(summary,indent=2,ensure_ascii=False));(R/'sources/additional_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
