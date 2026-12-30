"""완성물을 재고 참고 그림을 만든다: uv run --no-project --with pillow --with pymupdf python src/실측.py"""
import io,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent));sys.dont_write_bytecode=True
from 자료 import A
import fitz
from PIL import Image
O=Path(__file__).parent.parent/'참고그림'
def row(ims,h,gap=14,bg='#8a8a8a'):
    ims=[i.convert('RGB').resize((round(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
    c=Image.new('RGB',(sum(i.width for i in ims)+gap*(len(ims)+1),h+gap*2),bg);x=gap
    for i in ims: c.paste(i,(x,gap));x+=i.width+gap
    return c
def frames(f,n=6):
    p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',f],capture_output=True,text=True).stdout
    j=json.loads(p);s=j['streams'][0];d=float(j['format']['duration']);a=bool(subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip());o=[]
    for i in range(n):
        t=d*(i+.55)/n if i<n-1 else d-.6
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=-2:540','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
        o.append(Image.open(io.BytesIO(b)))
    return o,dict(size=[s['width'],s['height']],fps=eval(s['r_frame_rate']),sec=round(d,1),audio=a)
def one(k):
    a=A[k];d=O/k;d.mkdir(parents=True,exist_ok=True);m={}
    if a['cards']:
        c=[Image.open(x) for x in a['cards']];m['cards']=dict(n=len(c),size=list(c[0].size));row(c,460).save(d/'카드뉴스.jpg',quality=84)
    for n,key in (('포스터','poster'),('리플렛','leaf')):
        if a[key]:
            pg=[];mm=[];fo=set()
            for f in a[key]:
                for q in fitz.open(f):
                    mm.append([round(q.rect.width/72*25.4),round(q.rect.height/72*25.4)]);fo|={x[3].split('+')[-1] for x in q.get_fonts()}
                    z=900/q.rect.height if key=='poster' else 760/q.rect.height;x=q.get_pixmap(matrix=fitz.Matrix(z,z));pg.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
            m[key]=dict(files=len(a[key]),mm=mm,fonts=sorted(fo));row(pg,900 if key=='poster' else 760).save(d/f'{n}.jpg',quality=84)
    for n,key in (('세로','v'),('가로','h')):
        for i,f in enumerate(a[key]):
            im,x=frames(str(f));m.setdefault(key,[]).append(dict(file=f.name,**x));row(im,540 if key=='v' else 300).save(d/f'영상_{n}{i+1 if len(a[key])>1 else ""}.jpg',quality=80)
    return k,m
if __name__=='__main__':
    with ThreadPoolExecutor(6) as x: r=dict(x.map(one,A))
    (O.parent/'src/실측.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
    for k,m in r.items(): print(k,json.dumps(m,ensure_ascii=False))
