"""Run 1 contract, routing, status and manifest audit. Standard library only."""
import re,subprocess,sys,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def require(ok,msg):
    if not ok: raise SystemExit('FAIL '+str(msg))
def read(p):return (root/p).read_text(encoding='utf8')
def exists(p):
    require(p.resolve().is_relative_to(root) and p.is_file() and p.stat().st_size>0,p)
def audit():
    subprocess.run([sys.executable,'-I',str(root/'_tools/links.py')],check=True)
    router=read('AGENTS.md')
    require(len(router.splitlines())<=60,'router too long')
    docs=sorted(p for p in root.rglob('*.md') if '.git' not in p.parts)
    contracts=[p for p in docs if p.name=='CONTEXT.md']
    sizes=[]; inputs=links=0
    for p in docs:
        t=read(p)
        for dst in re.findall(r'\[[^\]]+\]\(([^)]+)\)',t):
            if dst.startswith(('https://','http://')):continue
            exists(p.parent/dst);links+=1
        if p.name in ('AGENTS.md','GEMINI.md','ASTRA.md','CLAUDE.md','CHATGPT.md','_index.md','check.md'):continue
        require(t.startswith('---\n') and '\n---\n# ' in t,p)
        front=t.split('---\n')[1]
        for key in ('type','status'):require(re.search('^'+key+r': [a-z0-9_-]+$',front,re.M),p)
        require('T'+'BD' not in t,p)
        if p.name!='CONTEXT.md':continue
        require(all(t.count('## '+s+'\n')==1 for s in ['Inputs','Process','Outputs','Check']),p)
        ins=t.split('## Inputs\n')[1].split('## Process')[0]
        size=len(router.encode())+len(t.encode())
        for role in ['Working','Reference']:
            names=re.findall('^- '+role+r' [^\n`]*`([^`]+)`',ins,re.M)
            require(names,p)
            for n in names:
                q=p.parent/n;exists(q);size+=q.stat().st_size;inputs+=1
        require(size<24000,'context exceeds rough token budget '+str(p))
        sizes.append((size,str(p.relative_to(root))))
    for folder in root.iterdir():
        if folder.is_dir() and not folder.name.startswith('.'):
            exists(folder/'CONTEXT.md')
            require(folder.name+'/' in router,'unrouted '+folder.name)
    for p in root.glob('0[3-9]_*/output'):
        exists(p/'CONTEXT.md')
        require(read(p/'check.md').splitlines()[0]=='pass',p)
        require('status: planned' in read(p/'sw-e001.md'),p)
    curr=next(root.glob('09_*/output/sw-e001.md'))
    for i in range(9,2,-1):
        require(curr.relative_to(root).parts[0].startswith(f'{i:02}_'),curr)
        curr=(curr.parent/re.search(r'\[Upstream decision\]\(([^)]+)\)',read(curr))[1]).resolve()
    require(curr==root/'00_intake/request.md',curr)
    seen={'-','ANCHOR'};targets=set()
    rows=[r for r in read('run2_prep/manifest.md').splitlines() if re.match(r'^\| [BCSV]\d\d ',r)]
    for r in rows:
        i,deps,path,card,brief,test=[x.strip(' `') for x in r.strip('|').split('|')]
        require(i not in seen and deps and set(deps.split())<=seen,r)
        base='run2/output/'+i.lower()+'/v01/'
        require(card==base+'card.md' and path==base+Path(path).name and len(test)>20 and brief,r)
        require(path not in targets and card not in targets and card!=path,r)
        seen.add(i);targets.update([path,card])
    require(len(rows)==35 and len(targets)==70,'slot count')
    state=read('02_handoffs/RUN_STATE.md')
    tasks=read('02_handoffs/OPEN_TASKS.md')
    ids=re.findall(r'^- \[[x ~!]\] (\w+)',tasks,re.M)
    require(len(ids)==len(set(ids)) and len(ids)>=28,'task IDs')
    remaining=re.findall(r'^- \[[~ ]\] (\w+)',tasks,re.M)
    require(('Exact next step '+remaining[0] in state) if remaining else ('STATUS: RUN_1_COMPLETE' in state and 'Exact next step' in state and len(re.findall(r'^- \[x\] ',tasks,re.M))==len(ids)),'cursor')
    for f in ['CLAUDE','GEMINI','ASTRA','CHATGPT']:
        require(len(read(f+'.md').splitlines())==1 and 'AGENTS.md' in read(f+'.md'),f)
    for p in root.rglob('*'):
        if '.git' in p.parts or not p.is_file():continue
        require(not p.is_symlink(),p)
        require(p.suffix.lower() not in {'.pem','.key','.png','.jpg','.mp4','.svg','.webp','.wav','.mov'},p)
        if p.suffix in ('.md','.py'):
            require(not re.search(r'(?:gh[pousr]_[A-Za-z0-9]{32,}|sk-[A-Za-z0-9_-]{32,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)',read(p)),p)
    print(f'PASS {len(contracts)} contracts, {inputs} strict inputs, {links} internal Markdown links, {len(rows)} slots, {len(ids)} tasks. Largest load {max(sizes)} bytes, estimated {math.ceil(max(sizes)[0]/3)} tokens.')
if __name__=='__main__':audit()
