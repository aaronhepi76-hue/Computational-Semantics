import json,re,unicodedata
from pathlib import Path
from difflib import SequenceMatcher
import requests
ROOT=Path('/tmp/social-understanding');OUT=ROOT/'sources/crossref'
dois={
'levine1993social':'10.1146/annurev.ps.44.020193.003101','callaghan2011early':'10.1111/j.1540-5834.2011.00591.x','kerr2004group':'10.1146/annurev.psych.55.090902.142009','clark1991grounding':'10.1037/10096-006','bohn2018common':'10.1111/cdep.12266','gumperz1992contextualization':'10.1017/CBO9780511519253.011','schieffelin1986language':'10.1146/annurev.an.15.100186.001155','lucy1997linguistic':'10.1146/annurev.anthro.26.1.291','spaepen2011number':'10.1073/pnas.1015975108','regier2005focal':'10.1073/pnas.0503281102','swidler1994new':'10.1146/annurev.so.20.080194.001513','medina2011relevance':'10.1080/02691728.2010.534568','hardwig1985epistemic':'10.2307/2026407','hardwig1991role':'10.2307/2027007','lazer2018science':'10.1126/science.aao2998','scribner1981psychology':'10.4159/harvard.9780674433014','adams2001bounds':'10.1080/09515080120033571','menary2010cognitive':'10.1057/9780230270866','mercier2017enigma':'10.4159/9780674977846','gumperz1982discourse':'10.1017/CBO9780511611834','gentner2003language':'10.7551/mitpress/4117.001.0001','latour1979laboratory':'10.1515/9781400820412','shapin1985leviathan':'10.1515/9781400838493','longino1990science':'10.1515/9780691216346','longino2002fate':'10.1515/9780691213729','goldman1999knowledge':'10.1093/0198238207.001.0001','kidd2017routledge':'10.4324/9781315212043','collins1990black':'10.4324/9780203900055','kohn2008trust':'10.1017/CBO9780511620966','zagzebski2012epistemic':'10.1093/acprof:oso/9780199936472.001.0001','sidnell2013handbook':'10.1002/9781118325001','sacks1974simplest':'10.1353/lan.1974.0010','goodwin1990conversation':'10.1146/annurev.an.19.100190.001435','grice1975logic':'10.1163/9789004368811_003','collins2004interaction':'10.1515/9781400851744','kitcher1993advancement':'10.1093/0195096533.001.0001','harding1991whose':'10.7591/9781501712951'}
def norm(s):
 s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]+',' ',s).strip()
summary=[]
for key,doi in dois.items():
 try:
  r=requests.get('https://api.crossref.org/works/'+doi,timeout=45);r.raise_for_status();m=r.json()['message']
  q=json.loads((OUT/(key+'.json')).read_text())['query'];title=' '.join((m.get('title') or [])+(m.get('subtitle') or []));score=SequenceMatcher(None,norm(q['title']),norm(title)).ratio()
  rec={'query':q,'match_score':score,'status':'direct_doi_match' if score>=.85 else 'needs_review','crossref':m,'verification_note':'Direct DOI lookup; intended original work/edition distinguished from later reprints where applicable.'}
  (OUT/(key+'.json')).write_text(json.dumps(rec,indent=2,ensure_ascii=False))
  summary.append({'key':key,'score':round(score,3),'status':rec['status'],'title':title,'doi':doi})
 except Exception as e:summary.append({'key':key,'status':'error','error':str(e),'doi':doi})
print(json.dumps(summary,indent=2,ensure_ascii=False))
(ROOT/'sources/direct_doi_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
