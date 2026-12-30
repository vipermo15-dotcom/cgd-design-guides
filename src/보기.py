"""눈으로 보는 HTML판(지침서.html): uv run --no-project --with markdown python src/보기.py"""
import re
from pathlib import Path
import markdown
G=Path(__file__).resolve().parent.parent
ids=re.findall(r'\(페이지별/([^)]+)\.md\)',(G/'README.md').read_text());M=lambda t:markdown.markdown(t,extensions=['tables','fenced_code','sane_lists'])
def sec(i,f):
    t=(G/f).read_text().replace('../','')
    t=re.sub(r'- \[ \] ','- ☐ ',t);h=M(re.sub(r'([^\n|\-\d])\n(- |1\. )',r'\1\n\n\2',t))
    h=re.sub(r'href="페이지별/([^"]+)\.md"',r'href="#p-\1"',h).replace('href="공통지침.md"','href="#common"').replace('href="README.md"','href="#top"').replace('<img ','<img loading="lazy" ')
    return f'<section id="{i}">{h}</section>'
name=lambda k:(G/f'페이지별/{k}.md').read_text().split('\n')[0][2:].split(':')[0]
nav='<a href="#top">처음</a><a href="#common">공통 지침</a>'+''.join(f'<a href="#p-{k}">{name(k)}</a>' for k in ids)
css="""*{box-sizing:border-box}html{scroll-padding-top:24px}body{margin:0;font:17px/1.7 Pretendard,"Apple SD Gothic Neo",sans-serif;color:#1a1a1a;background:#fff;word-break:keep-all;overflow-wrap:anywhere}nav{position:fixed;inset:0 auto 0 0;width:240px;overflow:auto;padding:24px 16px;border-right:1px solid #ddd;background:#f7f7f5}nav a{display:block;padding:6px 8px;color:#333;text-decoration:none;font-size:15px;line-height:1.4}nav a:hover{background:#e9e9e5}main{margin-left:240px;padding:0 48px 96px}section{max-width:920px;padding:48px 0;border-bottom:2px solid #1a1a1a}h1{font-size:34px;line-height:1.3;margin:0 0 20px}h2{font-size:23px;margin:44px 0 12px}h3{font-size:18px;margin:28px 0 8px}img{max-width:100%;display:block;border:1px solid #ddd}img[alt$="색 순서"]{max-width:min(640px,100%);border:0}table{border-collapse:collapse;width:100%;font-size:15px;margin:14px 0}th,td{border-bottom:1px solid #ddd;padding:9px 10px;text-align:left;vertical-align:top}pre{background:#f4f4f1;padding:16px;white-space:pre-wrap;font-size:14px}code{font-size:.9em}a{color:#1f45e0}@media(max-width:800px){nav{position:static;width:auto;max-height:220px;border:0}main{margin:0;padding:0 18px 60px}table{font-size:14px}th,td{padding:7px 5px}table{table-layout:fixed}h1{font-size:27px}}"""
out=(f'<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>홍보물 디자인 제작 지침서</title><style>{css}</style><nav>{nav}</nav><main>'+sec('top','README.md')+sec('common','공통지침.md')+''.join(sec('p-'+k,f'페이지별/{k}.md') for k in ids)+'</main></html>')
for n in('지침서.html','index.html'):(G/n).write_text(out)  # index.html은 웹 주소용
