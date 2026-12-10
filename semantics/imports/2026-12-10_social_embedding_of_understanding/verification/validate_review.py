from pathlib import Path
import json,re,sys
P=Path('/tmp/social-understanding/package/Social_Embedding_of_Understanding')
errors=[];notes=[]
for p in P.rglob('*'):
 if not p.is_file():continue
 if p.suffix in {'.md','.txt','.bib','.csv','.py','.json','.jsonl'}:
  try:p.read_text()
  except Exception as e:errors.append(f'text read {p}: {e}')
 if p.suffix=='.json':
  try:json.loads(p.read_text())
  except Exception as e:errors.append(f'JSON {p}: {e}')
curated=[l.split('|') for l in (P/'verification/curated_sources.txt').read_text().splitlines() if l.strip()]
bib=(P/'references/references.bib').read_text(); bibkeys=re.findall(r'@\w+\{([^,]+),',bib)
if len(bibkeys)!=len(set(bibkeys)):errors.append('duplicate BibTeX keys')
if len(bibkeys)!=len(curated):errors.append(f'bib count {len(bibkeys)} != curated {len(curated)}')
if set(bibkeys)!={x[0] for x in curated}:errors.append('bibliography/curated key mismatch')
for key,title,year,domain in curated:
 if not (P/'verification/raw_sources/sources/crossref'/(key+'.json')).exists():errors.append('raw source record missing: '+key)
used=set()
for pattern in ['*.md','notes/*.md','evidence/*.md']:
 for p in P.glob(pattern):used.update(re.findall(r'@([A-Za-z0-9_:-]+)',p.read_text()))
missing=used-set(bibkeys)
if missing:errors.append('unresolved citations: '+str(sorted(missing)))
required=['START_HERE.md','Social_Embedding_of_Human_Understanding.md','notes/01_cognitive_sciences.md','notes/02_linguistics.md','notes/03_sociology.md','notes/04_integration_and_methods.md','evidence/evidence_matrix.md','research_agenda.md','glossary.md','methodology.md','references/references.bib','references/source_register.md','verification/corrections.md','verification/primary_reading_notes.md']
for name in required:
 if not (P/name).is_file() or not (P/name).stat().st_size:errors.append('required missing: '+name)
notes.extend([f'{len(curated)} curated sources and bibliography entries',f'{len(used)} citation keys used and resolved',f'{len(list(P.rglob("*.md")))} Markdown files',f'{len(list((P/"searches").glob("*.csv")))} search CSV files'])
result={'errors':errors,'notes':notes,'file_count':len([p for p in P.rglob('*') if p.is_file()]),'package_bytes':sum(p.stat().st_size for p in P.rglob('*') if p.is_file())}
print(json.dumps(result,indent=2))
if errors:sys.exit(1)
