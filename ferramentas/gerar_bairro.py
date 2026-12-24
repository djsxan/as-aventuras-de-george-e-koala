"""Gera o bairro do jogo a partir do OpenStreetMap (© colaboradores do OpenStreetMap, ODbL) e do relevo SRTM.
1 metro = 1,15 unidade na horizontal; as coisas (andares, carros, pessoas) usam 1,7 a 1,85 unidade por metro."""
from mapa import *
import numpy as np, cv2, json, math, random, re
from scipy import ndimage as ndi
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from shapely.prepared import prep
random.seed(11); np.random.seed(11)
K=1.15; OUT=AQUI+'../'
import os; os.makedirs(OUT,exist_ok=True)
u=lambda p:(p[0]*K,p[1]*K)
POLYm=[(-1700,740),(-1640,560),(-1480,330),(-1400,140),(-1330,60),(-1040,0),(-960,-160),(-860,-420),(-800,-600),(-560,-640),(-330,-540),(-60,-560),(240,-640),(430,-560),(640,-780),(760,-1010),(960,-1150),(1300,-1260),(1700,-1330),(1840,-1330),(1720,-950),(1590,-520),(1590,60),(1790,130),(1900,330),(1840,640),(1560,940),(1180,1100),(900,980),(620,1030),(420,1080),(230,930),(60,1000),(-150,1030),(-350,1110),(-640,1180),(-820,1010),(-930,830),(-1100,840),(-1300,910),(-1500,850)]
POLY=Polygon([u(p) for p in POLYm]); WIDE=POLY.buffer(170); pP=prep(POLY); pW=prep(WIDE)
X0,Z0,X1,Z1=-2360,-1720,2360,1520      # área com relevo
# ---------- ruas ----------
LW=4.6
def width(h):
    t=h['t']; n=h['lanes']
    if t in('motorway','trunk'): return (n or 3)*LW
    if t in('primary',): return (n or 3)*LW
    if t=='secondary': return (n or 2)*LW
    if t=='tertiary': return max(2,(n or 2))*LW+.6 if h['ow']!='yes' else max(1.7,(n or 1.7))*LW
    if t in('residential','unclassified'): return 9.6 if h['ow']!='yes' and (n or 2)>=2 else 8.4
    if t=='living_street': return 7
    if t.endswith('_link'): return max(1.5,(n or 1.5))*LW
    if t=='service': return 5.2
    if t=='pedestrian': return 6.5
    if t=='cycleway': return 3.4
    if t=='steps': return 3
    return 2.7
CLS={'motorway':0,'trunk':0,'primary':0,'secondary':0,'tertiary':0,'residential':0,'unclassified':0,'living_street':0,'service':0,'pedestrian':1,'cycleway':2,'steps':3,'footway':1,'path':1}
roads=[]
for h in H:
    if (h['tun'] and h['tun']!='no') or len(h['p'])<2: continue
    if h['layer'].startswith('-'): continue
    ls=LineString([u(p) for p in h['p']])
    if not pW.intersects(ls) or ls.length<3: continue
    t=h['t'].replace('_link','')
    if t not in CLS: continue
    s=h['s']; cob = s in('sett','cobblestone','unhewn_cobblestone')
    if CLS[t]==0 and h['n'] in('Rua Pereira da Silva','Praça São Salvador','Largo do Machado') and s!='asphalt': cob=True
    kind=CLS[t]
    if kind==0 and cob: kind=4                      # paralelepípedo
    if kind==1 and h['t']=='path': kind=5            # trilha de terra
    roads.append(dict(ls=ls.simplify(.35),w=width(h),k=kind,n=h['n'],t=h['t'],ow=h['ow']=='yes',lanes=h['lanes'] or 0,br=bool(h['br'])))
car=[r for r in roads if r['k'] in(0,4)]
MAIN=('motorway','trunk','primary','secondary','tertiary','residential','unclassified','living_street')
street=[r for r in car if r['t'].replace('_link','') in MAIN]
print('ruas',len(roads),'carros',len(car),'km',sum(r['ls'].length for r in car)/K/1000)
# ---------- mar e areia ----------
R=2.0; rw,rh=int((X1-X0)/R),int((Z1-Z0)/R)
pt=lambda c: np.array([[(x-X0)/R,(z-Z0)/R] for x,z in c]).round().astype(np.int32)
coast=np.zeros((rh,rw),np.uint8)
for a in A:
    if a['k']=='natural:coastline': cv2.polylines(coast,[pt([u(p) for p in a['p']])],False,1,3)
cv2.polylines(coast,[pt([u((1867,-1488)),u((1880,-1560))])],False,1,3)
coast=cv2.dilate(coast,np.ones((3,3),np.uint8))
ff=coast.copy(); mask=np.zeros((rh+2,rw+2),np.uint8); seed=(int((2330-X0)/R),int((0-Z0)/R)); cv2.floodFill(ff,mask,seed,2)
water=(ff==2).astype(np.uint8); water=cv2.dilate(water,np.ones((5,5),np.uint8)); print('mar %',water.mean())
green=np.zeros((rh,rw),np.uint8); wood=green.copy(); plaza=green.copy(); pitch=[]; greens=[]
for a in A:
    if len(a['p'])<4 or a['p'][0]!=a['p'][-1]: continue
    q=[u(p) for p in a['p']]; pg=Polygon(q).buffer(0)
    if pg.is_empty or not pW.intersects(pg): continue
    k=a['k'].replace('R:','leisure:')
    if k in('leisure:park','landuse:grass','leisure:garden','landuse:flowerbed','natural:scrub','leisure:dog_park'): cv2.fillPoly(green,[pt(q)],1); greens.append(pg)
    if k in('natural:wood','landuse:forest','leisure:wood','leisure:forest'): cv2.fillPoly(wood,[pt(q)],1)
    if k=='leisure:pitch' and pg.area>60: pitch.append((a['sport'],pg))
for nm in('Praça São Salvador','Largo do Machado','Praça do Choro','Praça José de Alencar'):
    for a in A:
        if a['n']==nm and 'park' in a['k']: cv2.fillPoly(plaza,[pt([u(p) for p in a['p']])],1)
plaza_alice=Point(u((-372,256))).buffer(15); cv2.fillPoly(plaza,[pt(list(plaza_alice.exterior.coords))],1)
gx,gz=np.meshgrid(np.arange(rw)*R+X0,np.arange(rh)*R+Z0)
dsea=ndi.distance_transform_edt(1-water)*R
sand=((dsea>0)&(dsea<105)&(gx>1500)&(gz>-1480)&(gz<150)&(green==0)&(gx>1560-0.32*(gz+300).clip(-900,0))).astype(np.uint8)
# ---------- relevo ----------
EL=np.array([float(v) for v in open(AQUI+'dados/elev.txt').read().split()]).reshape(40,58)
lat=-22.9222-(np.arange(40)/39)*0.0253; lng=-43.2075+(np.arange(58)/57)*0.0425
ex=(lng-OLNG)*102520*K; ez=-(lat-OLAT)*110760*K
STEP=6.0; hx=np.arange(X0,X1+1,STEP); hz=np.arange(Z0,Z1+1,STEP); HX,HZ=np.meshgrid(hx,hz)
def samp(g,X,Z,o=3): return ndi.map_coordinates(g,[(Z-ez[0])/(ez[1]-ez[0]),(X-ex[0])/(ex[1]-ex[0])],order=o,mode='nearest')
mn=ndi.gaussian_filter(ndi.minimum_filter(EL,3),.7); sm=ndi.gaussian_filter(EL,.6)
t=np.clip((ndi.gaussian_filter(EL,1.1)-30)/45,0,1); base=mn*(1-t)+sm*t
hm=samp(base,HX,HZ)
ctrl=[(-22.9315483,-43.1885037,63),(-22.9342793,-43.1871758,15),(-22.9327985,-43.1858866,14),(-22.9309156,-43.1899884,39),(-22.9310427,-43.1907551,51),(-22.9365231,-43.1982677,92),(-22.9401507,-43.1995785,43),(-22.9400314,-43.1916268,25),(-22.9420305,-43.1916651,29),(-22.9337132,-43.1799516,9),(-22.9290703,-43.1768604,7),(-22.9304423,-43.1785859,7),(-22.9390286,-43.1944799,24),(-22.9330921,-43.1720995,3),(-22.9330,-43.1830,11),(-22.9360,-43.1772,6),(-22.9390,-43.1815,8),(-22.9372,-43.1900,20),(-22.9262,-43.1764,7),(-22.9405,-43.1770,5)]
num_=0; den=1e-3
for la,lo,e in ctrl:
    x,z=u(ll(la,lo)); r=e-samp(base,np.array([z*0+x]),np.array([z]))[0]; w=np.exp(-((HX-x)**2+(HZ-z)**2)/(2*300**2)); num_=num_+w*r; den=den+w
fl=np.clip((HX-350)/500,0,1)*np.clip((HZ+900)/200,0,1)      # planície do Flamengo
hm=hm+num_/den
low=5+np.clip((900-HX)/500,0,1)*4; vi=np.exp(-((HX-1660)**2+(HZ-820)**2)/(2*190**2))
hm=np.where(True, hm*(1-fl*(1-vi))+np.minimum(hm,low)*fl*(1-vi), hm)
VS=K*1.12
# rampa até o mar
ds=ndi.map_coordinates(dsea,[(HZ-Z0)/R,(HX-X0)/R],order=1,mode='nearest'); hm=np.minimum(hm,1.2+ds*0.10+np.clip(ds-120,0,None)*.5)
hm=np.where(ds<=1,-3,hm)*VS
# perfil suave das ruas, e o terreno se ajusta a elas
acc=np.zeros_like(hm); wt=np.zeros_like(hm)
hs=lambda X,Z,g=hm: ndi.map_coordinates(g,[(Z-Z0)/STEP,(X-X0)/STEP],order=1,mode='nearest')
from collections import defaultdict
byname=defaultdict(list)
lin=ndi.gaussian_filter(hm,2.2)
for r in sorted(car,key=lambda r:r['w']):
    L=r['ls'].length; n=max(2,int(L/3)); s=np.linspace(0,L,n); P=np.array([r['ls'].interpolate(q).coords[0] for q in s])
    z=hs(P[:,0],P[:,1],lin); z=ndi.gaussian_filter1d(z,max(1,14/3*1.6),mode='nearest') if n>6 else z
    ww=4 if r['t'] in('secondary','primary','tertiary','trunk','motorway') else 1
    N_=np.gradient(P,axis=0); N_=np.stack([-N_[:,1],N_[:,0]],1); N_/=np.maximum(1e-6,np.linalg.norm(N_,axis=1,keepdims=True))
    for o in np.arange(-r['w']/2-5,r['w']/2+5.1,3):
        Q=P+N_*o; i=np.round((Q[:,1]-Z0)/STEP).astype(int); j=np.round((Q[:,0]-X0)/STEP).astype(int); ok=(i>=0)&(j>=0)&(i<hm.shape[0])&(j<hm.shape[1])
        np.add.at(acc,(i[ok],j[ok]),z[ok]*ww); np.add.at(wt,(i[ok],j[ok]),ww)
m=wt>0; rz=np.where(m,acc/np.maximum(wt,1e-6),0)
nb=ndi.gaussian_filter(rz*m,1.0)/np.maximum(ndi.gaussian_filter(m.astype(float),1.0),1e-6); rz=np.where(m,nb,0)
d,(ii,jj)=ndi.distance_transform_edt(~m,return_indices=True); near=rz[ii,jj]; b=np.exp(-(d*STEP/22)**2)
hm=near*b+ndi.gaussian_filter(hm,1.0)*(1-b); hm=np.where(m,rz,hm); hm=ndi.gaussian_filter(hm,.55)
hm=np.where(ds<=1,-3,hm); hm=np.where((ds>1)&(hm<.7),.7,hm)
# borda: fora do limite o morro continua
print('altura',hm.min(),hm.max())
for n,p in {'liceu':(-458,-388),'alice':(-372,256),'cosme':(-1265,702),'largo':(804,-380),'glicerio':(-558,706),'salvador':(613,-39),'aliceAlta':(-1240,250),'pereirao':(-647,-463),'praia':(1450,0)}.items(): print(n,round(float(hs(np.array([p[0]*K]),np.array([p[1]*K]),hm)[0]),1),end=' ')
print()
enc=np.clip(np.round((hm+10)*100),0,65535).astype(np.uint16); cv2.imwrite(OUT+'bairro-relevo.png',np.dstack([np.zeros_like(enc),enc&255,enc>>8]).astype(np.uint8))
# ---------- prédios de verdade ----------
bufs=[r['ls'].buffer(r['w']/2+(2.4 if r['t'] in MAIN else .8),cap_style=2) for r in car]; RT=STRtree(bufs)
def cut(pg):
    idx=[i for i in RT.query(pg) if bufs[i].intersects(pg)]
    if idx: pg=pg.difference(unary_union([bufs[i] for i in idx]))
    if pg.geom_type!='Polygon':
        gs=[g for g in getattr(pg,'geoms',[]) if g.geom_type=='Polygon']; pg=max(gs,key=lambda g:g.area) if gs else Polygon()
    return pg
fav=[]
for a in A:
    if a['k']=='landuse:residential' and a['n'] in('Favela Pereira da Silva','Júlio Otoni','Guararapes','Cerro-Corá','Vila Cândido','Vila da Imaculada Conceição','Morro dos Prazeres','Morro do Escondidinho','Luiz Marcelino','Francisco de Castro','Vila Elza','Vila Anchieta'): fav.append(prep(Polygon([u(p) for p in a['p']]).buffer(6)))
stree=STRtree([r['ls'] for r in street]); mainl=[r['ls'] for r in street if r['t'] in('secondary','primary','trunk','tertiary') or r['n'] in('Rua General Glicério','Rua do Catete','Rua Marquês de Abrantes','Rua Senador Vergueiro','Praia do Flamengo','Rua Conde de Baependi','Rua Gago Coutinho','Rua Bento Lisboa')]; MT=STRtree(mainl)
LMK={'casa':(-408,-398,17),'liceu':(-458,-388,19),'casaAntiga':(-818,112,15),'vo':(842,-497,17),'largo':(804,-380,0),'saoSalvador':(613,-39,0),'glicerio':(-558,706,0),'alice':(-372,256,16),'guinle':(344,-392,0),'cosmeVelho':(-1262,716,24),'aterro':(1370,-180,0),'praia':(1480,-60,0),'guanabara':(231,363,0),'pereirao':(-647,-463,0),'skate':(1605.5,-1056.5,0),'rioCarioca':(-1420,650,0),'igreja':(657,-344,0),'fluminense':(178,238,0),'catete':(1028,-933,0),'laranjeirasPal':(286,-310,0),'morrinho':(-640,-430,9)}
res=[Point(u((x,z))).buffer(r*K) for x,z,r in LMK.values() if r]
out=[]; placed=[]
def add(pg,h,style,fixed=False):
    pg=pg.simplify(.45)
    if pg.is_empty or pg.area<16: return False
    out.append((pg,h,style)); placed.append(pg); return True
FL=5.1
def style_for(pg,c,area,lv,name,t):
    infav=any(f.contains(c) for f in fav); dm=min([mainl[i].distance(c) for i in MT.query(c.buffer(70))] or [99]); hill=float(hs(np.array([c.x]),np.array([c.y]),hm)[0])/VS
    if infav: return (lv or random.choice([1,2,2,3])), random.choice([8,8,9])
    if lv is None:
        if area<150*K*K: lv=random.choice([2,2,3]) if dm>30 else random.choice([2,3,3,4])
        elif area<260*K*K: lv=random.choice([3,4,5,7]) if hill<40 else random.choice([2,3,4])
        else: lv=(random.choice([8,9,10,11]) if dm<45 or c.x>450 else random.choice([5,6,8])) if hill<55 else random.choice([3,4,5,8])
        if t=='house': lv=2
    lv=min(lv,17)
    if lv<=3: return lv, random.choice([5,5,6]) if hill>20 or c.x<450 else random.choice([5,6,6])
    if abs(c.x/K+558)<190 and 560<c.y/K<1080: return min(max(lv,7),8),3                 # General Glicério: prédios brancos, janelas em fita
    return lv, random.choice([0,0,1,1,2,4] if lv>5 else [2,2,4,0])
named={'Palácio Guanabara':10,'Palácio do Catete':10,'Palácio Laranjeiras':10}
nB=0
for b in B:
    if len(b['p'])<4 or b['t'] in('roof','no','grandstand','stadium') or b['n'].startswith('Igreja Matriz'): continue
    pg=Polygon([u(p) for p in b['p']]).buffer(0)
    if pg.geom_type!='Polygon' or pg.area<18 or not pW.contains(pg.centroid): continue
    if any(r.intersects(pg) for r in res): continue
    lv=b['lv'] or (max(1,round(b['h']/3.05)) if b['h'] else None); c=pg.centroid; a0=pg.area; pg=cut(pg)
    if pg.is_empty or pg.area<a0*.3: continue
    if water[int((c.y-Z0)/R),int((c.x-X0)/R)]: continue
    if b['n'] in named: add(pg,3,named[b['n']]); continue
    l,s=style_for(pg,c,a0,lv,b['n'],b['t']); nB+=add(pg,l,s)
print('prédios reais',nB)
# lotes vazios na beira da rua ganham casas e prédios inventados
PT=STRtree(placed); extra=[]
grn=unary_union([g.buffer(0) for g in greens]).buffer(1); pg_=prep(grn); pit=prep(unary_union([g for _,g in pitch]).buffer(2))
for r in street:
    if r['t'] not in('secondary','tertiary','residential','living_street'): continue
    L=r['ls'].length; s=8
    while s<L-8:
        for sd in(-1,1):
            p=r['ls'].interpolate(s); q=r['ls'].interpolate(s+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; dx/=l; dy/=l
            w=random.uniform(11,16); dp=random.uniform(11,16); o=r['w']/2+3.2+dp/2; cx,cy=p.x-dy*o*sd,p.y+dx*o*sd
            if not pP.contains(Point(cx,cy)): continue
            if any(f.contains(Point(cx,cy)) for f in fav): continue
            i,j=int((cy-Z0)/R),int((cx-X0)/R)
            if water[i,j] or sand[i,j] or (wood[i,j] and random.random()<.55): continue
            pg=Polygon([(cx+dx*a*w/2-dy*b_*dp/2,cy+dy*a*w/2+dx*b_*dp/2) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))]); g2=pg.buffer(.8)
            if pg_.intersects(pg) or pit.intersects(pg) or any(q_.intersects(pg) for q_ in res): continue
            if any(placed[k].intersects(g2) for k in PT.query(g2)) or any(e.intersects(g2) for e in extra[-400:]) or any(bufs[k].intersects(pg) for k in RT.query(pg)): continue
            extra.append(pg); lvv,ss=style_for(pg,Point(cx,cy),200,None,'',''); out.append((pg,lvv,ss))
        s+=15
print('inventados',len(extra)); allb=[p for p,_,_ in out]; BT=STRtree(allb)
def free(x,z,r=1.2):
    q=Point(x,z).buffer(r); return not any(allb[k].intersects(q) for k in BT.query(q))
def onroad(x,z,r=.3):
    q=Point(x,z).buffer(r); return any(cb[k].intersects(q) for k in CT.query(q))
cb=[r['ls'].buffer(r['w']/2,cap_style=2) for r in car]; CT=STRtree(cb)
# ---------- cruzamentos ----------
nodes=defaultdict(int)
for r in street:
    c=list(r['ls'].coords)
    for i,p in enumerate(c): nodes[(round(p[0],1),round(p[1],1))]+= 1 if i in(0,len(c)-1) else 2
cross=[p for p,n in nodes.items() if n>=3]; XT=STRtree([Point(p) for p in cross])
nearx=lambda x,z,d: len(XT.query(Point(x,z).buffer(d)))>0
# ---------- árvores: g copa de rua, f figueira grande, y/p ipês, c coqueiro/palmeira, m mata ----------
trees=[]; tocc=set()
def tree(x,z,s,k,gap=5):
    c=(int(x//gap),int(z//gap))
    if any((c[0]+a,c[1]+b_) in tocc for a in(-1,0,1) for b_ in(-1,0,1)) if gap>4 else c in tocc: return
    i,j=int((z-Z0)/R),int((x-X0)/R)
    if not(0<=i<rh and 0<=j<rw) or water[i,j] or onroad(x,z,.4) or not free(x,z,.9): return
    if any(q.contains(Point(x,z)) for q in res) or skp.contains(Point(x,z)): return
    tocc.add(c); trees.append((x,z,s,k))
skc=u((1605.5,-1056.5)); skp=box(skc[0]-32,skc[1]-52,skc[0]+32,skc[1]+52)
for p in T:
    x,z=u(p)
    if pW.contains(Point(x,z)): tree(x,z,random.uniform(.85,1.2),random.choice('ggggfc') if x>1250 else random.choice('gggf'),3)
for r in street:
    if r['t'] in('motorway','trunk') or not pP.intersects(r['ls']): continue
    gl=r['n'] in('Rua Alice','Rua Pereira da Silva','Rua General Glicério','Rua das Laranjeiras','Rua Cosme Velho'); L=r['ls'].length; s=random.uniform(4,12)
    while s<L-4:
        for sd in(-1,1):
            if random.random()<(.86 if gl else .62):
                ss=s+random.uniform(-3,3); p=r['ls'].interpolate(ss); q=r['ls'].interpolate(ss+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; o=(r['w']/2+1.3)*sd; x,z=p.x-dy/l*o,p.y+dx/l*o
                if pP.contains(Point(x,z)) and not nearx(x,z,9): tree(x,z,random.uniform(.8,1.15),'f' if random.random()<(.22 if gl else .1) else random.choices('gypc',[86,5,4,5])[0],7)
        s+=random.uniform(13,19)
ys,xs=np.nonzero(green)
for i in np.random.permutation(len(xs))[:15000]:
    x,z=X0+xs[i]*R,Z0+ys[i]*R
    if pP.contains(Point(x,z)) and not pit.contains(Point(x,z)): tree(x,z,random.uniform(.85,1.35),random.choices('gfypc',[60,16,7,6,11])[0],9)
ys,xs=np.nonzero(wood|((hs(gx.ravel(),gz.ravel(),hm).reshape(gx.shape)>70)&(~np.isin(np.zeros_like(wood),1))).astype(np.uint8))
nw=0
for i in np.random.permutation(len(xs)):
    x,z=X0+xs[i]*R,Z0+ys[i]*R
    if nw>7000: break
    n0=len(trees); inside=pW.contains(Point(x,z)); tree(x,z,random.uniform(1.0,1.6) if inside else random.uniform(2.2,3.6),'m',9 if inside else 17); nw+=len(trees)-n0
for _ in range(9000):  # quintais
    x,z=random.uniform(X0,X1),random.uniform(Z0,Z1)
    if pP.contains(Point(x,z)) and not sand[int((z-Z0)/R),int((x-X0)/R)]: tree(x,z,random.uniform(.7,1.05),random.choices('gypc',[80,6,5,9])[0],11)
print('árvores',len(trees),{k:sum(t[3]==k for t in trees) for k in 'gfypcm'})
# ---------- carros estacionados, postes com fio ----------
cars=[]; poles=[]
for r in street:
    if not pP.intersects(r['ls']): continue
    L=r['ls'].length
    if r['t'] in('residential','tertiary','living_street') and L>24:
        s=10
        while s<L-10:
            for sd in((-1,1) if r['w']>9 else (1,)):
                if random.random()<(.008 if r['n'] in('Rua Alice','Rua Pereira da Silva','Rua General Glicério') else .034):
                    p=r['ls'].interpolate(s); q=r['ls'].interpolate(s+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; o=(r['w']/2-1.75)*sd; x,z=p.x-dy/l*o,p.y+dx/l*o
                    if pP.contains(Point(x,z)) and not nearx(x,z,13) and free(x,z,2.5) and not any(Point(x,z).distance(q_)<8 for q_ in res): cars.append((x,z,math.atan2(dx,dy)+(math.pi if sd<0 else 0)))
            s+=9.4
    if r['t'] in('residential','secondary','tertiary') and L>40:
        s=12; line=[]
        while s<L-6:
            p=r['ls'].interpolate(s); q=r['ls'].interpolate(s+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; o=r['w']/2+.55; x,z=p.x+dy/l*o,p.y-dx/l*o
            if pP.contains(Point(x,z)) and not onroad(x,z,.2): line.append((x,z))
            s+=34
        if len(line)>1: poles.append(line)
if len(cars)>1100: cars=random.sample(cars,1100)
print('carros',len(cars),'postes',sum(map(len,poles)))
# ---------- saída compacta (décimos de unidade, em diferenças) ----------
def e(c):
    px=py=0; o=[]
    for x,z in c: a,b_=round(x*10),round(z*10); o+= [a-px,b_-py]; px,py=a,b_
    return o
names=sorted({r['n'] for r in roads if r['n']}); ni={n:i for i,n in enumerate(names)}
J={'v':2,'k':K,'fonte':'© colaboradores do OpenStreetMap (ODbL)','area':[X0,Z0,X1,Z1],'relevo':{'x0':X0,'z0':Z0,'passo':STEP,'w':len(hx),'h':len(hz)},
 'limite':e(POLY.exterior.coords[:-1]),'nomes':names,
 'ruas':[[r['k'],round(r['w'],1),ni.get(r['n'],-1),r['t'],int(r['ow']),int(r['lanes']),e(r['ls'].coords)] for r in roads],
 'predios':[[s,int(l),e(p.exterior.coords[:-1])] for p,l,s in out],
 'arv':[[round(x*2),round(z*2),round(s*20),k] for x,z,s,k in trees],'carros':[[round(x*10),round(z*10),round(a*100)] for x,z,a in cars],'postes':[e(l) for l in poles],
 'quadras':[[sp,e(p.exterior.coords[:-1])] for sp,p in pitch if pP.intersects(p)],'cruz':[[round(x),round(z)] for x,z in cross if pP.contains(Point(x,z))],
 'lugares':{k:[round(v[0]*K,1),round(v[1]*K,1)] for k,v in LMK.items()},
 'lago':[e([u(p) for p in a['p'][:-1]]) for a in A if a['k']=='natural:water' and pP.intersects(Polygon([u(p) for p in a['p']]))],
 'rio':[e([u(p) for p in a['p']]) for a in A if a['k'].startswith('waterway') and a['tun'] in('','no') and pP.intersects(LineString([u(p) for p in a['p']]))],
 'tunel':[e([u(p) for p in h['p']][:1]+[u(p) for p in h['p']][-1:]) for h in H if h['tun']=='yes' and h['t'] in('primary','trunk','motorway','secondary') and pW.intersects(LineString([u(p) for p in h['p']]))],
 'praca':{n:e(max([Polygon([u(p) for p in a['p']]) for a in A if a['n']==n and 'park' in a['k']],key=lambda g:g.area).exterior.coords[:-1]) for n in('Praça São Salvador','Largo do Machado','Praça do Choro')},
 'igreja':e([u(p) for b in B if b['n'].startswith('Igreja Matriz') for p in b['p'][:-1]])}
json.dump(J,open(OUT+'bairro.json','w'),separators=(',',':'),ensure_ascii=False); print('json KB',os.path.getsize(OUT+'bairro.json')//1024)
# máscara: R verde, G praça de pedra portuguesa, B areia; e o mar em separado (no alfa invertido não dá: usa imagem própria)
g2=cv2.GaussianBlur((green|wood).astype(np.float32),(0,0),1.1); p2=cv2.GaussianBlur(plaza.astype(np.float32),(0,0),1.0); s2=cv2.GaussianBlur(np.maximum(sand,water).astype(np.float32),(0,0),1.4)
cv2.imwrite(OUT+'bairro-chao.png',(np.dstack([s2,p2,g2])*255).astype(np.uint8))   # BGR -> R=verde G=praça B=areia
# mapinha
S=.42; mm=np.full((int((Z1-Z0)*S),int((X1-X0)*S),3),(226,236,240),np.uint8); q=lambda c: np.array([[(x-X0)*S*8,(z-Z0)*S*8] for x,z in c]).round().astype(np.int32)
rs=lambda a: cv2.resize(a,(mm.shape[1],mm.shape[0]),interpolation=cv2.INTER_AREA)>0
mm[rs(green)]=(166,222,178); mm[rs(wood)]=(140,200,150); mm[rs(sand)]=(170,226,246); mm[rs(water)]=(226,190,120); mm[rs(plaza)]=(190,215,235)
for p,l,s in out: cv2.fillPoly(mm,[q(p.exterior.coords)],(206,214,222) if s not in(8,9) else (150,180,225),cv2.LINE_AA,3)
for r in sorted(car,key=lambda r:r['w']): cv2.polylines(mm,[q(r['ls'].coords)],False,(255,255,255) if r['w']<13 else (130,205,255),max(1,int(r['w']*S)),cv2.LINE_AA,3)
o_=np.ones(mm.shape[:2],np.uint8); cv2.fillPoly(o_,[q(POLY.exterior.coords)],0,shift=3); f=(o_>0); mm[f]=(mm[f]*.45+np.array([216,214,206])*.55).astype(np.uint8)
cv2.polylines(mm,[q(POLY.exterior.coords)],True,(96,120,150),4,cv2.LINE_AA,3); cv2.imwrite(OUT+'bairro-mapa.png',mm); print(mm.shape)
