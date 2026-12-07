"""Reproducible measurements; production source stays unchanged."""
import ast
from collections import Counter
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
import sys
from cognitive_complexity.api import get_cognitive_complexity
from radon.complexity import cc_visit, cc_rank
from radon.metrics import mi_parameters, mi_compute, mi_rank
from radon.raw import analyze
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'analysis'
OUT.mkdir(exist_ok=True)
SOURCE = ROOT / 'schedule' / '__init__.py'
source = SOURCE.read_text(encoding='utf-8')
tree = ast.parse(source)
methods = {}
for block in cc_visit(source):
    if hasattr(block, 'methods'):
        for method in block.methods:
            methods[f'{block.name}.{method.name}'] = method
functions, classes = [], []
for cls in (n for n in tree.body if isinstance(n, ast.ClassDef)):
    members = [n for n in cls.body if isinstance(n, ast.FunctionDef)]
    attributes = sorted({n.attr for m in members for n in ast.walk(m)
        if isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Store)
        and isinstance(n.value, ast.Name) and n.value.id == 'self'})
    classes.append({'class': cls.name, 'line': cls.lineno,
        'physical_span': cls.end_lineno-cls.lineno+1, 'methods': len(members),
        'attributes_written': attributes,
        'wmc_sum_radon_cc': sum(methods[f'{cls.name}.{m.name}'].complexity for m in members)})
    for func in members:
        block = methods[f'{cls.name}.{func.name}']
        functions.append({'name': f'{cls.name}.{func.name}', 'line': func.lineno,
            'end_line': func.end_lineno, 'physical_span': func.end_lineno-func.lineno+1,
            'cc': block.complexity, 'cc_rank': cc_rank(block.complexity),
            'cognitive': get_cognitive_complexity(func)})
imports = set()
for n in ast.walk(tree):
    if isinstance(n, ast.Import):
        imports.update(a.name.split('.')[0] for a in n.names)
    elif isinstance(n, ast.ImportFrom):
        imports.add((n.module or '').split('.')[0])
params = mi_parameters(source, count_multi=True)
score = mi_compute(*params)
data = {'commit': subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'python': sys.version, 'versions': {n: version(n) for n in
        ['radon','cognitive-complexity','pylint','ruff','pytest','coverage','pytz']},
    'scope': 'schedule/__init__.py only; excludes tests, docs, demo and analysis scripts',
    'raw': analyze(source)._asdict(),
    'mi': {'value': score, 'rank': mi_rank(score),
        'parameters': dict(zip(['halstead_volume','total_cc','lloc','comment_percent'],params)),
        'count_multiline_strings_as_comments': True,
        'without_multiline_comments': mi_compute(*mi_parameters(source,count_multi=False))},
    'imports_unique_roots': sorted(imports), 'classes': classes,
    'methods': sorted(functions,key=lambda r:-r['cc'])}
commands = {
    'radon-cc':['radon','cc','schedule','-s','-a'],
    'radon-mi':['radon','mi','schedule','-s'],
    'radon-raw':['radon','raw','schedule'],
    'pylint':['pylint','schedule','--output-format=json','--persistent=n'],
    'ruff':['ruff','check','schedule','--select','E,F,B,SIM,C4,PLR','--output-format','json']}
statuses = {}
for name,args in commands.items():
    result = subprocess.run([sys.executable,'-m',*args],cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
    (OUT/(name+('.json' if name in ('pylint','ruff') else '.txt'))).write_text(result.stdout,encoding='utf-8')
    statuses[name] = {'command':'python -m '+' '.join(args),'exit_code':result.returncode,'stderr':result.stderr}
    if name in ('pylint','ruff'):
        findings=json.loads(result.stdout)
        data[name]={'count':len(findings),'by_rule':dict(Counter(f.get('symbol',f.get('code')) for f in findings))}
(OUT/'commands.json').write_text(json.dumps(statuses,indent=2),encoding='utf-8')
(OUT/'metrics.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
selected=['Scheduler.get_next_run','Job.at','Job.until','Job._schedule_next_run','Job._correct_utc_offset']
for row in functions:
    if row['name'] in selected: print(row)
print('MI:',data['mi'])
print('Classes:',classes)
print('Raw:',data['raw'])
