"""Create a new episode intake by copying its template. Never overwrite an existing record."""
import argparse
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser(description=__doc__)
a.add_argument('episode')
a.add_argument('stage',choices=['00','03','04','05','06','07','08','09'])
args=a.parse_args()
if not re.fullmatch(r'SW-E[0-9]{3,6}',args.episode) or args.episode=='SW-E001':
    a.error('Use an unused SW-E number with three to six digits. SW-E001 is the pilot.')
key=args.episode.lower()
stages=[next(root.glob(i+'_*')) for i in ('00','03','04','05','06','07','08','09')]
index=next(i for i,p in enumerate(stages) if p.name.startswith(args.stage))
dest=stages[index]/'output'/key
if dest.exists(): a.error('Existing record. Resume it in place.')
if index:
    prior=stages[index-1]/'output'/key
    record=prior/'record.md'
    check=prior/'check.md'
    if not (record.is_file() and check.is_file() and check.read_text().splitlines()[:1]==['pass']
            and re.search(r'^status: approved$',record.read_text(),re.M)
            and re.search(r'^episode: '+args.episode+r'$',record.read_text(),re.M)):
        a.error('Prior episode record needs matching ID, approval and pass verdict.')
    source='../../../'+record.relative_to(root).as_posix()
else:
    source='../../request.md'
reference='../../method.md' if index else '../../../01_governance/charter.md'
tmpl=root/'_templates'
form=(tmpl/('stage.md' if index else 'brief.md')).read_text()
form=form.replace('episode: null','episode: '+args.episode).replace('phase: null','phase: '+stages[index].name).replace('upstream: null','upstream: '+source)
form+='\n[Input]('+source+')\n'
contract=(tmpl/'contract.md').read_text().replace('{upstream-record}',source).replace('{method-file}',reference).replace('{result-file}','record.md')
gate=(stages[index]/'CONTEXT.md').read_text().split('## Check\n')[1]
contract=contract.split('## Check\n')[0].replace('Replace both variables with exact paths relative to this copy.', 'Use the [parent procedure](../../CONTEXT.md) with this episode’s input. Treat the pilot only as an example.')+'## Check\n'+gate
dest.mkdir(parents=True)
(dest/'CONTEXT.md').write_text(contract)
(dest/'record.md').write_text(form)
print(dest.relative_to(root))
