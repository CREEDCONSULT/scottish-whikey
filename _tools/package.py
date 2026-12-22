"""Build or verify a deterministic ZIP from a clean staged snapshot or extracted workspace."""
import sys,subprocess,zipfile,os,hashlib,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
dest=root/'dist/scottish-whiskey-icm-run1.zip'
def run(*cmd,cwd=root):return subprocess.check_output(cmd,cwd=cwd)
def verify(z):
    with zipfile.ZipFile(z) as archive:
        if archive.testzip() or archive.namelist()!=names:raise SystemExit('Archive CRC or inventory mismatch')
        for n in names:
            if archive.read(n)!=(root/n).read_bytes():raise SystemExit('Mismatch '+n)
        with tempfile.TemporaryDirectory() as d:
            archive.extractall(d)
            print(run(sys.executable,'-I','_tools/audit.py',cwd=d).decode().strip())
    print('PASS',len(names),'members',z.stat().st_size,'bytes',hashlib.sha256(z.read_bytes()).hexdigest())
run(sys.executable,'-I','_tools/audit.py')
if (root/'.git').exists():
    paths=run('git','ls-files','-z').decode().strip('\0').split('\0')
    if run('git','diff','--name-only','--', '.',':(exclude)dist/*.zip').strip():raise SystemExit('Stage source changes before packaging')
else:paths=[p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()]
names=sorted(n for n in paths if n!=dest.relative_to(root).as_posix())
for n in names:
    p=root/n
    if (not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root) or
        any(k in p.relative_to(root).parts for k in ('.git','__pycache__','.private','node_modules')) or
        p.name.startswith(('.env','~')) or p.suffix.lower() not in {'.py','.md','.gitignore'} and p.name not in {'LICENSE','.gitignore'}):
        raise SystemExit('Unsafe or unexpected entry '+n)
if '--verify' in sys.argv:verify(dest)
else:
    dest.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root.parent) as d:
        z=Path(d)/dest.name
        with zipfile.ZipFile(z,'w') as archive:
            for n in names:
                info=zipfile.ZipInfo(n,(2026,12,22,0,0,0));info.create_system=3;info.external_attr=0o100644<<16
                archive.writestr(info,(root/n).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        verify(z);os.replace(z,dest)
