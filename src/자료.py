"""페이지마다 완성물 위치. 실측.py와 만들기.py가 함께 쓴다."""
from pathlib import Path
import glob
B=Path.home()/'Desktop/27컴그홍보'
import os
PUB=Path(os.environ.get('CGD_PUB','pub'))  # 공개 랜딩 저장소(cgd-recruit-landing)를 내려받은 폴더
def g(p): return sorted(glob.glob(str(B/p)))
CU='카드뉴스_고도화_시안_2026-12-26/카드/';PO='랜딩페이지_포스터_시안_2026-12-26/포스터/CGD_포스터_'
def old(k,leaf='',v=(),h=()): return dict(cards=g(f'{CU}{k}/*.png'),poster=g(f'{PO}{k}_A3.pdf'),leaf=g(leaf) if leaf else [],v=[PUB/x for x in v],h=[PUB/x for x in h])
def new(d,l,cards='카드뉴스/*.png'): return dict(cards=g(f'{d}/{cards}'),poster=g(f'{d}/포스터/*.pdf'),leaf=g(f'{d}/리플렛/*_A4.pdf'),v=[PUB/f'{l}/media/film-v.mp4'],h=[PUB/f'{l}/media/film-w.mp4'])
L3='리플렛_3종_시안_2026-12-27/완성/CGD_리플렛_';AD='광고포스터_랜딩시안_2026-12-28/poster/';LA='리플렛_광고포스터_시안_2026-12-28/완성/CGD_리플렛_'
D='인포그래픽_랜딩시안_2026-12-30/';N='야간_인스타툰_한벌_시안_2026-12-28/';R='디자인으로가는길_인쇄물_시안_2026-12-28/';DN='주야간_잡지형_2026-12-29/'
A={
'root':old('root','리플렛_대표_시안_2026-12-27/완성/*_A4.pdf',['media/short_jan_30s_9x16.mp4'],['media/promo_jan_90s_narration.mp4']),
'factory':old('factory',L3+'상상공장_A4.pdf',['factory/media/factory_90s_9x16.mp4'],['factory/media/factory_90s_16x9.mp4']),
'walk':old('walk',L3+'산책길_A4.pdf',['walk/media/walk60-v.mp4'],['walk/media/walk60-h.mp4']),
'reserved':old('reserved'),
'red-stage':old('red-stage','',['red-stage/media/film-tall.mp4'],['red-stage/media/film-wide.mp4']),
'chair':old('chair','',['chair/film.mp4']),
'dot-classroom':old('dot-classroom',L3+'도트교실_A4.pdf',['dot-classroom/film/dot90-tall.mp4'],['dot-classroom/film/dot90-wide.mp4']),
'film':old('film','',['film/dot-30.mp4','film/pencil-8.mp4']),
'e8':old('e8','',['e8/tall.mp4'],['e8/wide.mp4']),
'dot90':old('dot90','',['dot90/vertical-30.mp4'],['dot90/horizontal-30.mp4']),
'interactive':old('interactive','',['interactive/media/short_jan_30s_9x16.mp4'],['interactive/media/promo_jan_90s_narration.mp4']),
'series':dict(cards=[],poster=[],leaf=[],v=[PUB/'series/ep1.mp4',PUB/'series/ep8.mp4'],h=[]),
'bus-road':dict(cards=g(R+'카드/*.png'),poster=g(R+'포스터/*.pdf'),leaf=g(R+'리플렛/*_A4.pdf'),v=[PUB/'bus-road/media/road-tall.mp4'],h=[PUB/'bus-road/media/road-wide.mp4']),
'fields':dict(cards=[],poster=[],leaf=[],v=[],h=[]),
'spring':dict(cards=g(AD+'*디자인.png'),poster=g(AD+'봄에는디자인_A3.pdf'),leaf=g(LA+'봄에는디자인_A4.pdf'),v=[PUB/'spring/media/film-spring-v.mp4'],h=[PUB/'spring/media/film-spring-w.mp4']),
'136':dict(cards=[],poster=g(AD+'136_*_A3.pdf'),leaf=g(LA+'한남대로136_A4.pdf'),v=[PUB/'136/media/film-136-v.mp4'],h=[PUB/'136/media/film-136-w.mp4']),
'night':dict(cards=g(N+'카드/*.png'),poster=g(N+'포스터/*.pdf'),leaf=g(N+'리플렛/*_A4.pdf'),v=[PUB/'night/video/night-v.mp4'],h=[PUB/'night/video/night-h.mp4']),
'4cut':new('네컷만화_홍보물_2026-12-28','4cut'),'goods':new('굿즈_홍보물_2026-12-28','goods'),'blank':new('편집디자인_홍보물_2026-12-29','blank'),
'type':new('타이포그래피_홍보물_2026-12-29','type'),'brand':new('브랜드디자인_홍보물_2026-12-29','brand'),'package':new('패키지_홍보물_2026-12-30','package'),
'day-night':dict(cards=g(DN+'card?.png'),poster=g(DN+'poster.pdf'),leaf=g('주야간_DayNight_개선시안_2026-12-29/리플렛/*_A4.pdf'),v=[PUB/'day-night/day-night.mp4'],h=[]),
'with':new('디자인과걷다_홍보물_2026-12-31','with'),
**{k:new(d,k) for k,d in dict(say='할말은크게_홍보물_2027-01-01',focus='초점_홍보물_2027-01-01',forward='앞으로_홍보물_2027-01-01',build='내일을짓다_홍보물_2027-01-01',cell='한칸비움_홍보물_2027-01-01',brush='붓자국_홍보물_2027-01-01',pull='끌린다_홍보물_2027-01-01',zero='이륙_홍보물_2026-12-31').items()},
'desk':dict(cards=g(D+'카드뉴스/*.png'),poster=g(D+'포스터/*.pdf'),leaf=g(D+'리플렛/*_A4.pdf'),v=[PUB/'desk/video.mp4'],h=[]),
}
