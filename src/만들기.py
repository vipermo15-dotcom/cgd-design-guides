"""지침서 묶음을 만든다: uv run --no-project --with pillow python src/만들기.py  (내용은 내용1.py·내용2.py·글/공통지침.md를 고친다)"""
import ast,json,re,shutil,sys
from pathlib import Path
from PIL import Image,ImageDraw
sys.dont_write_bytecode=True
S=Path(__file__).resolve().parent;G=S.parent;B=G.parent;sys.path.insert(0,str(S))
from 내용1 import G1
from 내용2 import G2
from 내용3 import G3
from 카드 import CARD,card_md
P={**G1,**G2,**G3};assert set(P)==set(CARD);J=json.loads((S/'실측.json').read_text());REPO='https://github.com/vipermo15-dotcom/cgd-design-guides';PUB='https://vipermo15-dotcom.github.io/cgd-recruit-landing/'
VJ=json.loads((G/'버전.json').read_text());VER=lambda k:(lambda x:f"v{x['버전']} ({x['날짜']})")(VJ['페이지'].get(k,VJ))
TH={'136':'h136','4cut':'cut4','fields':'field-dot'};TD=B/'랜딩페이지_대시보드_최종안_2026-12-27/thumbs'
def consts(f):
    d={}
    for n in ast.parse((B/f).read_text()).body:
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name):
            try:d[n.targets[0].id]=ast.literal_eval(n.value)
            except ValueError:pass
    return d
PO=consts('랜딩페이지_포스터_시안_2026-12-26/그림생성.py');KO=consts('카드뉴스_고도화_시안_2026-12-26/그림생성.py')
W={'night':'야간_인스타툰_한벌_시안_2026-12-28/원화','4cut':'네컷만화_랜딩시안_2026-12-28/src/원화','goods':'굿즈_랜딩시안_2026-12-28/src/원화','blank':'편집디자인_랜딩시안_2026-12-29/src/원화','brand':'브랜드디자인_랜딩시안_2026-12-29/src/원화','package':'패키지_랜딩시안_2026-12-29/src/원화','spring':'광고포스터_랜딩시안_2026-12-28/src/원본','136':'광고포스터_랜딩시안_2026-12-28/src/원본','day-night':'주야간_DayNight_개선시안_2026-12-29/원화','desk':'인포그래픽_랜딩시안_2026-12-30/원화','with':'디자인과걷다_랜딩시안_2026-12-31/src/원화','fields':'관심분야_가_디자인골목_2026-12-28/src/사진원본'}
W.update({k:f'{d}_랜딩시안_{x}/src/원화' for k,d,x in [('focus','초점','2027-01-01'),('say','할말은크게','2027-01-01'),('build','내일을짓다','2027-01-01'),('cell','한칸비움','2027-01-01'),('brush','붓자국','2027-01-01'),('pull','끌린다','2026-12-31'),('zero','이륙','2026-12-31')]})
NEW={'film':'film-','chair':'chair-','factory':'factory-','red-stage':'red-','dot-classroom':'dot-','dot90':'dot90-','e8':'e8-','interactive':'int-','series':'series-','4cut':'cut-','136':'room-','root':'root-','walk':'walk-','night':'night-','reserved':'reserved-'}
C1,C2='카드뉴스_1순위5세트_시안_2027-01-02','카드뉴스_나머지24세트_시안_2027-01-02'
def newcards(k):
    '''새 카드 시안 폴더와 장수. 지침의 장수와 다르면 멈춘다'''
    for c,s in((C1,'학과장 확정'),(C2,'학과장 확인 대기')):
        if (B/c/'카드'/k).is_dir():
            n=len(list((B/c/'카드'/k).glob('*.png')));assert n==len(CARD[k]['장']),(k,n);return f"새 카드 시안 {n}장은 이 Mac의 `~/Desktop/27컴그홍보/{c}/카드/{k}/`에 있다({s}, 게시 전). 게시 전이라 이 저장소에는 그림을 넣지 않았다."
    raise SystemExit(k+' 새 카드 없음')
def newprompts(k):
    p=NEW.get(k);return [('새 카드 '+f.parent.name,f.read_text().strip()) for c in(C1,C2) for f in sorted((B/c/'src/원화').glob('*/p.txt')) if p and f.parent.name.startswith(p)]
def prompts(k):
    o=newprompts(k)
    if k in PO['A']:o+=[('포스터 그림 공통',PO['COMMON']),('포스터 장면',PO['A'][k])]
    if k in KO.get('A',{}):o+=[('카드 2번 그림 공통',KO['COMMON']),('카드 2번 장면',KO['A'][k])]
    if k in W:
        for f in sorted((B/W[k]).rglob('*.txt'),key=lambda f:(f.stem!='style',str(f))):
            if f.name=='log.txt' or '옛그림' in str(f) or f.stat().st_size>30000:continue
            if k=='with' and f.stem=='walk':continue  # 시험용 지시문
            if k=='spring' and (f.stem[0] in 'pr' or f.stem in('공통도트','공통방')) or k=='136' and (f.stem[0]=='a' or f.stem=='공통사진'):continue
            o.append((str(f.relative_to(B/W[k]).with_suffix('')),f.read_text().strip()))
    return o
clean=lambda s:s.replace(str(Path.home()),'~')
def palette(k,cs):
    n=len(cs);im=Image.new('RGB',(n*150,90),'#fff');d=ImageDraw.Draw(im)
    for i,(_,v,_) in enumerate(cs):
        m=re.findall(r'#[0-9A-Fa-f]{6}',v)
        for q,c in enumerate(m):d.rectangle([i*150+q*150//len(m),0,i*150+(q+1)*150//len(m)-1,89],fill=c)
    im=im.convert('RGB');ImageDraw.Draw(im).rectangle([0,0,n*150-1,89],outline='#999');im.save(G/'참고그림'/k/'색.png')
mm=lambda a:'×'.join(map(str,a))
def vids(L):return '<br>'.join(f"{mm(x['size'])}, {x['fps']:g}fps, {x['sec']:g}초, {'소리 있음' if x['audio'] else '무음'}" for x in L)
def table(k):
    j=J.get(k,{});c=j.get('cards');p=j.get('poster');l=j.get('leaf');N='**아직 없음**'
    return '\n'.join(['| 산출물 | 예전에 만든 완성본 |','|---|---|',
    f"| 카드뉴스 | {str(c['n'])+'장, '+mm(c['size'])+'px' if c else N} |",
    f"| 포스터 | {str(p['files'])+'종, '+mm(p['mm'][0])+'mm' if p else N} |",
    f"| 3단 리플렛 | {'양면 '+str(len(l['mm']))+'쪽, '+mm(l['mm'][0])+'mm' if l else N} |",
    f"| 모션 세로 | {vids(j['v'])+(' (12편 가운데 2편을 잰 값)' if k=='series' else '') if j.get('v') else N} |",f"| 모션 가로 | {vids(j['h']) if j.get('h') else N} |"])
li=lambda L:'\n'.join('- '+x for x in L)
def body(k,up='../'):
    g=P[k];pics=lambda n,alt:''.join(f"\n![{g['이름']} {alt}]({up}참고그림/{k}/{f.name})\n" for f in sorted((G/'참고그림'/k).glob(n)))
    cs=card_md(k)
    pr=prompts(k)
    T=g['제목'].replace(' /','')
    return f"""# {g['이름']}{'' if T==g['이름'] else ': '+T}

공개 페이지: {PUB}{g['주소']}
스타일 이름: {g['별명']}
지침서 버전: {VER(k)}

{g['핵심']}
{pics('랜딩.jpg','랜딩 첫 화면')}
**먼저 [공통 지침]({up}공통지침.md)을 읽는다.** 크기, 날짜, 금지 사항은 거기에 있다.

{table(k)}

## 색
{pics('색.png','색 순서')}
| 이름 | 값 | 쓰는 곳 |
|---|---|---|
{chr(10).join(f'| {a} | `{b}` | {c} |' for a,b,c in g['색'])}

## 글자

{g['글자']}

## 그림

{g['그림']}

{f'그림을 만들 때 쓴 지시문 원문: [그림지시문/{k}.md]({up}그림지시문/{k}.md)' if pr else '보관된 지시문이 없다. 위 설명과 참고 그림으로 새로 쓴다.'if k not in('type','forward') else '글자만 쓰므로 그림 지시문이 없다.' if k=='type' else '블록은 코드로 그리므로 그림 지시문이 없다.'}

## 카드뉴스

{cs}

### 새 카드와 예전 카드

{newcards(k)}

아래 그림은 예전에 만든 카드다. 그림체와 색만 참고하고 글, 과목, 장 순서는 위 표를 따른다.
{pics('카드뉴스.jpg','카드뉴스') or chr(10)+'예전 카드는 없다.'+chr(10)}
## 포스터

{g['포스터']}
{pics('포스터.jpg','포스터')}
## 3단 리플렛

{li(g['리플렛'])}
{pics('리플렛.jpg','리플렛 겉면과 안쪽')}
## 모션그래픽 세로

{li(g['세로'])}
{pics('영상_세로*.jpg','세로 영상 장면')}
## 모션그래픽 가로

{li(g['가로'])}
{pics('영상_가로*.jpg','가로 영상 장면')}
## 조심할 점

{li(g['주의'])}

## 원본

이 Mac의 `~/Desktop/27컴그홍보/`를 기준으로 적었다. 원본은 복사해서 쓰고 직접 고치지 않는다.

{li('`'+x+'`' if '저장소' not in x else x for x in g['원본'])}
"""
ALL=[('일반 모집','root factory walk reserved red-stage bus-road e8 interactive'.split()),('이야기와 영상','chair film series 4cut night'.split()),('수업과 분야','dot-classroom dot90 fields blank type brand package goods'.split()),('광고와 정보','spring 136 day-night desk with'.split()),('큰 글자와 사진','focus say forward build cell brush pull zero'.split())]
assert sorted(sum((x for _,x in ALL),[]))==sorted(P)
def req(k):return f"""{REPO} 저장소를 내려받아 README.md, 공통지침.md, 페이지별/{k}.md를 순서대로 읽고 참고그림/{k}의 그림을 열어 본 뒤 작업해 줘. 지침서 버전이 v{VJ['버전']} 이상인지 확인해 줘.
내려받을 수 없으면 이 Mac의 ~/Desktop/27컴그홍보/{G.name}/ 폴더를 읽어 줘.
만들 것: 카드뉴스 / 포스터 / 양면 3단 리플렛 / 모션그래픽 세로·가로 (필요한 것만 남기기)
바꿀 내용: (없으면 지침 그대로)
시안을 먼저 보여 주고, 게시는 내가 확인한 뒤에 해 줘."""
def main():
    for d in('페이지별','그림지시문'):shutil.rmtree(G/d,ignore_errors=True);(G/d).mkdir()
    for k,g in P.items():
        (G/'참고그림'/k).mkdir(exist_ok=True);im=Image.open(TD/f'{TH.get(k,k)}.jpg').convert('RGB');im.save(G/'참고그림'/k/'랜딩.jpg',quality=85);palette(k,g['색'])
        if pr:=prompts(k):(G/'그림지시문'/f'{k}.md').write_text(clean(f"# {g['이름']} 그림 지시문\n\n실제로 쓴 원문이다. 참고 그림을 함께 넣어야 같은 화풍이 나온다. 다시 쓸 때는 빨간 원, 글자, 잘림이 없는지 공통 지침으로 확인한다.\n\n"+'\n\n'.join(f'## {a}\n\n```text\n{b}\n```' for a,b in pr)+'\n'))
        (G/'페이지별'/f'{k}.md').write_text(clean(body(k)))
    ct=(S/'글/공통지침.md').read_text();(G/'공통지침.md').write_text(ct)
    ok=lambda k,n:'있음' if J.get(k,{}).get(n) else '없음'
    rows='\n'.join(f"\n### {t}\n\n| 페이지 | 넣을 이름 | 카드 | 포스터 | 리플렛 | 세로 | 가로 |\n|---|---|---|---|---|---|---|\n"+'\n'.join(f"| [{P[k]['이름']}](페이지별/{k}.md) | `{k}` | {' | '.join(ok(k,n) for n in('cards','poster','leaf','v','h'))} |" for k in L) for t,L in ALL)
    (G/'README.md').write_text(f"""# 컴퓨터그래픽디자인과 홍보물 디자인 제작 지침서

**버전 v{VJ['버전']}** ({VJ['날짜']}). 학과 정보: {VJ['공고대조']}

랜딩페이지 {len(P)}곳의 카드뉴스, 포스터, 양면 3단 리플렛, 모션그래픽(세로·가로)을 같은 디자인으로 다시 만들거나 이어서 만들기 위한 지침이다. Codex가 읽고 바로 작업할 수 있게 썼다.

## Codex에 붙여 넣을 요청문

`walk` 자리에 아래 표의 「넣을 이름」을 넣는다.

```text
{req('walk')}
```

## 읽는 순서

1. [공통지침.md](공통지침.md): 규격, 학과 정보, 금지 사항, 점검표
2. 페이지별 지침: 색, 글자, 장면, 배치, 참고 그림
3. [그림지시문](그림지시문/): 그림을 만들 때 쓴 원문

「없음」은 이 표를 잰 2026년 12월 말~2027년 1월 1일에 없던 것이다. 새 카드 시안은 34곳 185장이 모두 있으며 게시 전이다. 위치는 페이지별 지침에 적었다.
{rows}

## 버전 기록

| 버전 | 날짜 | 바뀐 내용 |
|---|---|---|
{chr(10).join(f"| v{x['버전']} | {x['날짜']} | {x['내용']} |" for x in VJ['기록'])}

번호는 `버전.json`에서 관리한다. v1.2는 공개하지 않은 초안이며 내용은 v2.0에 모두 들어 있다. 디자인이나 규격이 바뀌면 앞자리를, 날짜와 문구만 고치면 뒷자리를 올린다. 한 페이지만 고쳤을 때는 「페이지」에 그 페이지의 버전과 날짜를 적는다.

## 그 밖의 파일

- [전체_한파일.md](전체_한파일.md): 공통 지침과 {len(P)}곳의 지침을 한 문서로 묶은 것
- [웹으로 보기](https://vipermo15-dotcom.github.io/cgd-design-guides/): 설치 없이 그림과 함께 보는 판(`index.html`, `지침서.html`과 같은 내용)
- [SKILL.md](SKILL.md): Codex 스킬로 설치할 때 쓰는 파일
- `src/`: 이 지침서를 만드는 파일. 내용을 고치면 `src/내용1.py`, `내용2.py`, `내용3.py`, 카드뉴스는 `카드.py`, `글/공통지침.md`를 고치고 `src/만들기.py`를 실행한다

저장소에는 작은 참고 그림만 있다. 인쇄용 PDF와 영상 원본은 학과장 Mac과 각 비공개 저장소에 있다.

기준일: {VJ['날짜']}. 모집 날짜와 서류는 2027년 1월 4일 공고와 대조해야 한다.
""")
    (G/'SKILL.md').write_text(f"""---
name: cgd-design-guides
description: 컴퓨터그래픽디자인과 랜딩페이지 {len(P)}곳의 카드뉴스, 포스터, 양면 3단 리플렛, 모션그래픽(세로·가로)을 정해진 디자인대로 만들 때 쓴다. 페이지 이름이나 스타일 별명(walk_path, dot_class, bus_road 등)과 함께 홍보물을 요청받으면 사용한다.
---

# 홍보물 디자인 지침 사용법

1. 이 폴더에 `공통지침.md`가 없으면 `git clone https://github.com/vipermo15-dotcom/cgd-design-guides`로 내려받는다. 있으면 `git pull --ff-only`로 최신 버전인지 확인한다.
2. `공통지침.md`를 끝까지 읽는다.
3. 아래 표에서 페이지를 찾아 `페이지별/<이름>.md`를 읽고 `참고그림/<이름>/`의 그림을 모두 열어 본다.
4. 원본 폴더가 있으면 복사해서 고친다. 없으면 지침과 참고 그림으로 새로 만든다.
5. 공통 지침 7장의 점검표를 통과시키고 시안을 먼저 보여 준다.
6. 게시, 예약, 발송, 인쇄 발주는 승인받은 뒤에만 한다.

페이지가 정해지지 않았으면 어울리는 두세 곳을 제안하고 고르게 한다. 요청한 산출물만 만든다.

| 이름 | 페이지 | 스타일 별명 |
|---|---|---|
{chr(10).join(f"| {k} | {g['이름']} | {g['별명']} |" for k,g in P.items())}
""")
    down=lambda t:re.sub(r'(?m)^(#+) ',r'#\1 ',t)
    (G/'전체_한파일.md').write_text(clean(f"# 홍보물 디자인 제작 지침서 전체\n\n버전 v{VJ['버전']} ({VJ['날짜']})\n\n공통 지침과 {len(P)}곳의 페이지별 지침을 묶었다.\n\n"+down(ct)+'\n'+'\n---\n\n'.join(down(body(k,'')) for _,L in ALL for k in L)))
    print(len(P),{k:len(prompts(k)) for k in P})
main()
