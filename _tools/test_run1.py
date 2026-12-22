"""Exercise failure behavior without changing the actual workspace."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,subprocess,sys
root=Path(__file__).resolve().parents[1]
with TemporaryDirectory() as tmp:
    d=Path(tmp)/'copy'
    shutil.copytree(root,d,ignore=shutil.ignore_patterns('.git','*.zip','__pycache__'))
    def call(tool,*args,ok=True):
        r=subprocess.run([sys.executable,'-I','_tools/'+tool+'.py',*args],cwd=d,capture_output=True,text=True)
        if (r.returncode==0)!=ok:raise RuntimeError(r.stdout+r.stderr)
    call('audit')
    for path,old,new in [
        ('03_research/CONTEXT.md','../00_intake/request.md','../00_intake/absent.md'),
        ('AGENTS.md','README.md','missing.md'),
        ('run2_prep/manifest.md','| B01 | - |','| B01 | V11 |'),
        ('04_editorial/output/check.md','pass','fail: continuity'),
        ('02_handoffs/RUN_STATE.md','Exact next step','Cursor removed'),
        ('_templates/_index.md','(brief.md)','(removed.md)')]:
        p=d/path; original=p.read_text()
        if old not in original:raise RuntimeError(old)
        p.write_text(original.replace(old,new,1))
        call('audit',ok=False)
        p.write_text(original)
        print('Rejected',path)
    def make(stage,ok=True):call('new_episode','SW-E002',stage,ok=ok)
    make('00')
    make('00',False)
    make('03',False)
    for s,nxt in zip(['00','03','04','05','06','07','08'],['03','04','05','06','07','08','09']):
        p=next(d.glob(s+'_*/output/sw-e002/record.md'))
        p.write_text(p.read_text().replace('status: draft','status: approved'))
        (p.parent/'check.md').write_text('pass\n')
        make(nxt)
    call('links')
    print('PASS episode creation, collision and unapproved predecessor refusal, isolated seven-step handoff')
