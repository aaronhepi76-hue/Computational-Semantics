import shutil, subprocess, sys
from pathlib import Path
B = Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/v_610')
SRC = (B/'scripts/validate_repo.py').read_text()
PY = '/tmp/claude-0/s/926410731695/scratchpad/hvenv/bin/python'
M = {
 'M1 drop status check': ('''                status = bib[key].get("verification", "").strip().lower()
                if status not in OK_STATUSES:
                    errors.append(f"{rel}: cites @{key} with verification={status or 'missing'}")''', '''                pass'''),
 'M2 OK_STATUSES+unverifiable': ('OK_STATUSES = {"verified", "corrected"}', 'OK_STATUSES = {"verified", "corrected", "unverifiable"}'),
 'M3 drop CHAPTER_FIELDS': ('''            missing = CHAPTER_FIELDS - fm.keys()
            if missing:
                errors.append''', '''            missing = CHAPTER_FIELDS - fm.keys()
            if False:
                errors.append'''),
 'M4 drop synth no-FM error': ('''        if fm is None:
            errors.append(f"{rel}: no front matter")
        else:
            missing = CHAPTER''', '''        if fm is None:
            pass
        else:
            missing = CHAPTER'''),
 'M5 drop NOTE_FIELDS': ('''        missing = NOTE_FIELDS - fm.keys()
        if missing:''', '''        missing = NOTE_FIELDS - fm.keys()
        if False:'''),
 'M6 drop sem title': ('''            if "title" not in fm or not title_val:''', '''            if False:'''),
 'M7 drop sem created/imported': ('''            if not has_prov_date:''', '''            if False:'''),
 'M8 drop non-dict check': ('''            if not isinstance(rec, dict):
                errors.append(f"{rel}[{i}]: record is not a JSON object")
                continue''', '''            if not isinstance(rec, dict):
                continue'''),
 'M9 drop notes Marr warn': ('''            warnings.append(f"{rel}: no [Marr:...] tags")''', '''            pass'''),
 'M10 drop not-in-bib': ('''                errors.append(f"{rel}: cites @{key}, not in references.bib")''', '''                pass'''),
 'M11 invalid JSON crash': ('''        except json.JSONDecodeError as exc:''', '''        except KeyError as exc:'''),
 'M12 drop review Marr err': ('''        if p.is_relative_to(p_info.review_dir) and not MARR_RE.search(text):''', '''        if False:'''),
 'M13 drop dup key': ('''        if key in entries:
            err_list.append''', '''        if False:
            err_list.append'''),
}
work = Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/mutwork')
if work.exists(): shutil.rmtree(work)
shutil.copytree(B, work, ignore=shutil.ignore_patterns('.git'))
for name,(old,new) in M.items():
    assert SRC.count(old)==1, name
    (work/'scripts/validate_repo.py').write_text(SRC.replace(old,new))
    r = subprocess.run([PY,'-m','pytest','tests/fable_harness/test_validate_repo.py','-q','-p','no:cacheprovider','-x'],cwd=work,capture_output=True,text=True,env={'PYTHONPATH':'src','PATH':'/usr/bin:/bin'})
    last=[l for l in r.stdout.splitlines() if ' passed' in l or ' failed' in l]
    print(f"{name:32s} -> {'SURVIVED' if r.returncode==0 else 'KILLED'}  {last[-1] if last else r.stdout[-200:]}")
(work/'scripts/validate_repo.py').write_text(SRC)
