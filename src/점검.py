"""링크·그림·원본 경로·개인정보·누락 점검: python3 src/점검.py"""
import re,sys,struct
from pathlib import Path
from urllib.parse import unquote
G=Path(__file__).resolve().parent.parent;B=G.parent;bad=[];n=0
for f in [*G.glob('*.md'),*G.glob('페이지별/*.md'),*G.glob('그림지시문/*.md')]:
    t=f.read_text()
    for a in re.findall(r'\]\(([^)]+)\)',t):
        if a.startswith('http'):continue
        n+=1
        if not (f.parent/unquote(a)).exists():bad.append((f.name,'링크',a))
    for p in (r'/Users/',r'/private/tmp',r'[\w.]+@[\w]+\.(com|net|kr)',r'sk-[A-Za-z0-9]{10}',r'ghp_',r'mong',r'01[016]-?\d{3,4}-?\d{4}'):
        for m in re.finditer(p,t):bad.append((f.name,'개인정보·경로',t[max(0,m.start()-30):m.end()+20].replace('\n',' ')))
for f in G.glob('src/**/*.py'):
    if f.name!='점검.py' and re.search(r'/Users/|/private/tmp',f.read_text()):bad.append((f.name,'경로'))
for f in G.glob('페이지별/*.md'):
    t=f.read_text()
    for h in ('색','글자','그림','카드뉴스','포스터','3단 리플렛','모션그래픽 세로','모션그래픽 가로','조심할 점','원본'):
        if f'\n## {h}\n' not in t:bad.append((f.name,'항목',h))
    for l in re.findall(r'(?m)^- `([^`]+)`$',t.split('\n## 원본')[1]):
        for p in re.split(r', (?=[a-z]+-)',l.split(' (')[0]):
            q=Path(p.strip()).expanduser() if p.startswith('~') else B/p.strip()
            if not q.exists() and not p.startswith('카드 틀') and not (Path.home()/'CGD-MOTION-PRODUCTION/styles'/p.strip()).exists():bad.append((f.name,'원본 폴더',p))
print('링크',n,'문제',len(bad));[print(*b,sep=' | ') for b in bad]
