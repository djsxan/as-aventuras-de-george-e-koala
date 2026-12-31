"""Gera o bairro do jogo. Ruas e praças: OpenStreetMap (© colaboradores do OpenStreetMap, ODbL).
Prédios (contorno e altura medidos), terreno a laser de 2019 e foto aérea de 2024 (CC BY 4.0): Prefeitura do Rio / Instituto Pereira Passos (DATA.RIO).
1 metro = 1,15 unidade na horizontal; as coisas (andares, carros, pessoas) usam 1,45 a 1,85 unidade por metro."""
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
POLY=Polygon([u(p) for p in POLYm]).union(Polygon([(-125,1060),(-125,1300),(-70,1352),(150,1372),(300,1330),(430,1265),(430,1100)])); assert POLY.geom_type=='Polygon';  # 29/12: pracinha da Assunção, Bambina e Marquês de Olinda entram na área de passeio
POLY=POLY.union(Polygon([(440,-600),(420,-740),(436,-890),(490,-985),(535,-1080),(640,-1092),(700,-1125),(770,-1200),(830,-1300),(930,-1400),(1000,-1500),(1030,-1689.5),(1425,-1689.5),(1440,-1590),(1520,-1510),(1560,-1470),(1540,-1400),(1104,-1100),(900,-850),(760,-600),(560,-560)])); POLY=Polygon(POLY.exterior);  # 29/12 nº 48: Catete alto, Pedro Américo, Barão de Guaratiba, Ladeira da Glória e Tavares Bastos entram na área de passeio
WIDE=POLY.buffer(170).intersection(box(-2355,-1715,2355,1512)); pP=prep(POLY); pW=prep(WIDE)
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
    if h['t'] in('steps','footway') and not h['n'] and LineString([(-480,-464),(-468.6,-434.7)]).buffer(4).contains(ls): continue   # escadinha da portaria: redesenhada à mão
    if not pW.intersects(ls) or ls.length<3: continue
    t=h['t'].replace('_link','')
    if t not in CLS: continue
    if not h['n'] and h['t']=='residential' and abs(ls.centroid.x+475)<14 and abs(ls.centroid.y+485)<22: h['t']=t='footway'; h['cond']=1   # caminho do condomínio entre os blocos, não é rua
    s=h['s']; cob = s in('sett','cobblestone','unhewn_cobblestone')
    if CLS[t]==0 and h['n'] in('Rua Pereira da Silva','Praça São Salvador','Largo do Machado') and s!='asphalt': cob=True
    kind=CLS[t]
    if kind==0 and cob: kind=4                      # paralelepípedo
    if kind==1 and h['t']=='path': kind=5            # trilha de terra
    if h.get('cond'): ls=LineString([(-469.2,-425.5),(-472.8,-437),(-476,-453),(-481.3,-464.6),(-496.2,-519.2)] if ls.coords[0][1]>-440 or ls.coords[-1][1]>-440 else [(-480.5,-464.8),(-470,-467.2),(-459.8,-472.9),(-477,-530.5)])
    roads.append(dict(ls=ls.simplify(.35),w=5.4 if h.get('cond') else width(h),k=kind,n=h['n'],t=h['t'],ow=h['ow']=='yes',lanes=h['lanes'] or 0,br=bool(h['br'])))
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
cv2.fillPoly(plaza,[pt([(-449,260),(-441,264),(-414,299.5),(-411,309),(-428,306.5),(-446,302),(-456,292),(-454,268)])],1)   # pracinha da Rua Alice, pela foto aérea
gx,gz=np.meshgrid(np.arange(rw)*R+X0,np.arange(rh)*R+Z0)
dsea=ndi.distance_transform_edt(1-water)*R
sand=((dsea>0)&(dsea<105)&(gx>1500)&(gz>-1480)&(gz<150)&(green==0)&(gx>1560-0.32*(gz+300).clip(-900,0))).astype(np.uint8)
# ---------- foto aérea: o que é verde de verdade ----------
ORT=cv2.imread(AQUI+'dados/orto.jpg'); opx=lambda X,Z:((X/K+2050)/1.5,(Z/K+1495)/1.5)
def otex(img,X,Z): u_,v_=opx(X,Z); return cv2.remap(img,u_.astype(np.float32),v_.astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
of=cv2.GaussianBlur(ORT,(0,0),.8).astype(np.float32); sB,sG,sR=of[...,0],of[...,1],of[...,2]; su=of.sum(2)+12; ex=(2*sG-sR-sB)/su; lum=su/3
vegf=((ex>.045)|((ex>.03)&(lum<55)&(sG>=sR)&(sB<sG-2)))&(lum<205); vegf=cv2.morphologyEx(vegf.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
canf=(vegf>0)&(lum<92); canf=cv2.morphologyEx(canf.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
veg=(otex((vegf*255).astype(np.uint8),gx,gz)>110).astype(np.uint8); can=(otex((canf*255).astype(np.uint8),gx,gz)>110).astype(np.uint8); dens=cv2.blur(can.astype(np.float32),(31,31))
print('verde na foto',veg.mean().round(3),'copas',can.mean().round(3))
# ---------- relevo ----------
MD=np.array([float(v) for v in open(AQUI+'dados/mdt.txt').read().split()],float); MD=np.append(MD,[-99]*(411*283-len(MD))).reshape(283,411)/10
nod=MD<-5; MD[nod]=0; md=MD.copy()
if nod.any(): ii=ndi.distance_transform_edt(nod,return_distances=False,return_indices=True); md=MD[ii[0],ii[1]]
STEP=6.0; hx=np.arange(X0,X1+1,STEP); hz=np.arange(Z0,Z1+1,STEP); HX,HZ=np.meshgrid(hx,hz)
hm=ndi.map_coordinates(md,[(HZ/K+1495)/10,(HX/K+2050)/10],order=1,mode='nearest')
VS=K*1.12
# rampa até o mar
ds=ndi.map_coordinates(dsea,[(HZ-Z0)/R,(HX-X0)/R],order=1,mode='nearest'); hm=np.where(HX>1450,np.minimum(hm,1.0+ds*0.12+np.clip(ds-90,0,None)*.6),hm); hm=np.maximum(hm,.6)
hm=np.where(ds<=1,-3,hm)*VS
# perfil suave das ruas, e o terreno se ajusta a elas
acc=np.zeros_like(hm); wt=np.zeros_like(hm)
hs=lambda X,Z,g=hm: ndi.map_coordinates(g,[(Z-Z0)/STEP,(X-X0)/STEP],order=1,mode='nearest')
from collections import defaultdict
byname=defaultdict(list)
lin=ndi.gaussian_filter(hm,.8)
for r in sorted(car,key=lambda r:r['w']):
    L=r['ls'].length; n=max(2,int(L/3)); s=np.linspace(0,L,n); P=np.array([r['ls'].interpolate(q).coords[0] for q in s])
    z=hs(P[:,0],P[:,1],lin); z=ndi.gaussian_filter1d(z,max(1,7/3*1.4),mode='nearest') if n>6 else z
    ww=4 if r['t'] in('secondary','primary','tertiary','trunk','motorway') else 1
    N_=np.gradient(P,axis=0); N_=np.stack([-N_[:,1],N_[:,0]],1); N_/=np.maximum(1e-6,np.linalg.norm(N_,axis=1,keepdims=True))
    for o in np.arange(-r['w']/2-3,r['w']/2+3.1,3):
        Q=P+N_*o; i=np.round((Q[:,1]-Z0)/STEP).astype(int); j=np.round((Q[:,0]-X0)/STEP).astype(int); ok=(i>=0)&(j>=0)&(i<hm.shape[0])&(j<hm.shape[1])
        np.add.at(acc,(i[ok],j[ok]),z[ok]*ww); np.add.at(wt,(i[ok],j[ok]),ww)
m=wt>0; rz=np.where(m,acc/np.maximum(wt,1e-6),0)
nb=ndi.gaussian_filter(rz*m,1.0)/np.maximum(ndi.gaussian_filter(m.astype(float),1.0),1e-6); rz=np.where(m,nb,0)
d,(ii,jj)=ndi.distance_transform_edt(~m,return_indices=True); near=rz[ii,jj]; b=np.exp(-(d*STEP/10)**2)
hm=near*b+ndi.gaussian_filter(hm,.45)*(1-b); hm=np.where(m,rz,hm); hm=ndi.gaussian_filter(hm,.35)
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
stree=STRtree([r['ls'] for r in street]); mainl=[r['ls'] for r in street if r['t'] in('secondary','primary','trunk','tertiary') or r['n'] in('Rua General Glicério','Rua do Catete','Rua Marquês de Abrantes','Rua Senador Vergueiro','Praia do Flamengo','Rua Conde de Baependi','Rua Gago Coutinho','Rua Bento Lisboa')]; MT=STRtree(mainl)
LMK={'casa':(-408,-398,0),'liceu':(-462,-364,0),'casaAntiga':(-818,112,0),'vo':(750.6,-560.8,0),'largo':(804,-380,0),'saoSalvador':(613,-39,0),'glicerio':(-558,706,0),'alice':(-372,256,12),'guinle':(344,-392,0),'cosmeVelho':(-1262,716,18),'aterro':(1370,-180,0),'praia':(1480,-60,0),'guanabara':(231,363,0),'pereirao':(-647,-463,0),'skate':(1605.5,-1056.5,0),'rioCarioca':(-1420,650,0),'igreja':(657,-344,0),'fluminense':(178,238,0),'catete':(1028,-933,0),'laranjeirasPal':(286,-310,0),'morrinho':(-640,-430,7)}
res=[Point(u((x,z))).buffer(r*K) for x,z,r in LMK.values() if r]
out=[]; placed=[]; church=[Polygon([u(p) for p in b['p']]).buffer(3) for b in B if b['n'].startswith('Igreja Matriz')]; pal=[Point(u(LMK[k][:2])) for k in('guanabara','catete','laranjeirasPal')]
VAL=set('A101 A102F A103 A103F A104 A104F A105 A105F A106 A106F A107 A108 A109 A110 A121 A113 A113F A119 A122 A116'.split()); nB=0
def dec10(g):
    x=y=0; o=[]
    for p in g.split(' '): a,b=p.split(','); x+=int(a); y+=int(b); o.append((x/10,y/10))
    return o
# lotes que a planta da prefeitura grava com a altura da torre: na foto aérea são embasamento, pátio ou piscina, e as torres de dentro têm contorno próprio
LOTE=[(-518,121,6489),(63,10,1338),(64,11,2012),(1386,-966,2286),(1133,186,3727),(1360,53,1584),(1354,402,2243),(1107,312,1339),(969,760,1375),(1010,250,1426),(897,620,2208),(723,143,1404),(371,1270,2304),(325,1261,2571),(403,1292,5703),(-125,247,2586),(-273,352,1468),(-87,-509,1614),(738,-766,20315),(735,-764,19368),(602,-588,2575),(527,-527,4939),(530,-527,4224),(498,-575,1561),(-458,111,3907),(-519,136,1787),(-241,27,1611),(696,-266,4343),(688,-289,1808),(1586,585,1481),(1546,605,1364),(1566,595,1416),(1440,674,2461),(1649,577,4912),(1171,939,4044)]
LOTE2={738}   # contorno repetido do mesmo lote
nlt=0
for l in open(AQUI+'dados/edif.txt').read().split('\n'):
    t,al,ba,g=l.split('|'); al=int(al)/10; F=t.endswith('F')
    if al>12 and abs(al-int(ba)/10)<.05: al=5.5   # topo gravado como altura
    if t not in VAL or al<2 or g.count(',')<3: continue
    pg=Polygon([u(p) for p in dec10(g)]).buffer(0)
    if pg.geom_type!='Polygon' or pg.area<(9 if F else 14) or not pW.contains(pg.centroid): continue
    c=pg.centroid
    if t in('A113','A113F','A119','A116') and pg.area<26: continue
    lt_=min((q for q in LOTE if abs(q[2]-pg.area)<q[2]*.12 and abs(q[0]-c.x)<5 and abs(q[1]-c.y)<5),key=lambda q:abs(q[2]-pg.area),default=None) if al>18 else None
    if lt_:
        nlt+=1
        if lt_[0] in LOTE2: continue
        al=7.2
    if any(r.intersects(pg) for r in res) or any(q.contains(c) for q in church): continue
    a0=pg.area; pg=cut(pg)
    if pg.is_empty or pg.area<a0*.35: continue
    i,j=int((c.y-Z0)/R),int((c.x-X0)/R)
    if water[i,j]: continue
    # cor do telhado na foto
    px=np.array([opx(x,z) for x,z in pg.buffer(-1.2).exterior.coords] if pg.buffer(-1.2).geom_type=='Polygon' and pg.buffer(-1.2).area>4 else [opx(c.x,c.y)]).round().astype(np.int32)
    x0,y0=px.min(0); x1,y1=px.max(0)+1; x0=max(0,x0); y0=max(0,y0); sub=ORT[y0:y1,x0:x1]
    if sub.size:
        mk=np.zeros(sub.shape[:2],np.uint8); cv2.fillPoly(mk,[px-[x0,y0]],1); q=sub[mk>0]; q=q if len(q) else sub.reshape(-1,3); b_,g_,r_=np.median(q,0)
    else: b_,g_,r_=150,155,160
    red=r_>g_*1.16 and r_>b_*1.28 and r_>70; k_=min(1.9,175/max(60,(r_+g_+b_)/3)); rgb=[int(min(15,max(0,v*k_/17))) for v in(r_,g_,b_)]
    lv=max(1,round(al/3.05)); infv=F
    if t=='A122': sty=12; al=-al
    elif any(pg.buffer(4).contains(p) for p in pal): sty=10
    elif infv or (-1915<c.x<-1738 and 845<c.y<935): sty=8 if (int(c.x*7+c.y*3)%10)<4 else 9
    elif lv<=3:
        rect=pg.minimum_rotated_rectangle
        if red and pg.area/rect.area>.84: pg=rect
        sty=5 if (int(c.x)+int(c.y))%3 else 6
        if t=='A121' or pg.area>900: sty=12 if not red else 6
        if lt_: sty=0   # embasamento: janelas e térreo de portaria, garagem ou loja, e não parede de galpão
    else:
        dm=abs(c.x/K+558)<190 and 560<c.y/K<1080
        sty=3 if dm else [0,0,1,1,2,4,1,0][(int(c.x*3+c.y*5))%8] if lv>5 else [2,2,4,0][(int(c.x*3+c.y*5))%4]
    pg=pg.simplify(.5 if not F else .7)
    if pg.is_empty or pg.geom_type!='Polygon' or pg.area<9: continue
    out.append((pg,lv,sty,al,red,rgb)); placed.append(pg); nB+=1
print('prédios medidos',nB)
allb=[o[0] for o in out]; BT=STRtree(allb); grn=unary_union([g.buffer(0) for g in greens]).buffer(1); pit=prep(unary_union([g for _,g in pitch]).buffer(2))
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
ys,xs=np.nonzero(can&(1-water)); perm=np.random.permutation(len(xs))
for i in perm:   # cidade e parques
    x,z=X0+(xs[i]+random.random())*R,Z0+(ys[i]+random.random())*R; dn=dens[ys[i],xs[i]]
    if dn>.72 or not pP.contains(Point(x,z)) or pit.contains(Point(x,z)): continue
    if sum(1 for t in trees if 0) or len(trees)>9000: break
    tree(x,z,random.uniform(.8,1.25),random.choices('gfypc',[70,15,4,3,8] if z>-1600 and x>1230*K else [80,13,3,2,2])[0],7 if dn<.45 else 8)
nc=len(trees)
for i in perm:   # mata fechada
    if len(trees)-nc>13500: break
    x,z=X0+xs[i]*R,Z0+ys[i]*R; inside=pW.contains(Point(x,z))
    if inside and dens[ys[i],xs[i]]<=.72: continue
    tree(x,z,random.uniform(1.0,1.55) if inside else random.uniform(1.9,3.0),'m',7 if inside else 14)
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
# mais carros parados no meio-fio (sorteio à parte, para não mexer em mais nada)
import random as _rm
_R=_rm.Random(27); n0=len(cars)
for r in street:
    if r['t'] not in('residential','tertiary') or r['n'] in('Rua Alice','Rua Pereira da Silva','Rua General Glicério','Rua Professor Ortiz Monteiro') or r['w']<7.5 or not pP.intersects(r['ls']): continue
    L=r['ls'].length; s=12; fila=0
    while s<L-12:
        if fila<=0: fila=_R.choice((1,2,2,3)); s+=_R.choice((9.4,18.8,28.2,37.6))
        if s>=L-12: break
        p=r['ls'].interpolate(s); q=r['ls'].interpolate(s+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; o=r['w']/2-1.75; x,z=p.x-dy/l*o,p.y+dx/l*o
        if pP.contains(Point(x,z)) and not nearx(x,z,14) and free(x,z,2.5) and not any(Point(x,z).distance(q_)<9 for q_ in res) and all(math.hypot(x-c[0],z-c[1])>9 for c in cars) and all(o_ is r or o_['n']==r['n'] or o_['ls'].distance(Point(x,z))>8 for o_ in street): cars.append((x,z,math.atan2(dx,dy)))
        s+=9.4; fila-=1
mais=cars[n0:]; _R.shuffle(mais); cars[n0:]=mais[:430]
print('carros a mais',len(cars)-n0)
if len(cars)>1100: cars=random.sample(cars,1100)
print('carros',len(cars),'postes',sum(map(len,poles)))
# ---------- saída compacta (décimos de unidade, em diferenças) ----------
def e(c):
    px=py=0; o=[]
    for x,z in c: a,b_=round(x*10),round(z*10); o+= [a-px,b_-py]; px,py=a,b_
    return o
names=sorted({r['n'] for r in roads if r['n']}); ni={n:i for i,n in enumerate(names)}
# cor da parede vista da rua, prédio por prédio (x, z do centro no jogo, cor). Observada a olho; vai crescendo.
FACH=[(-490,-446,0xc8b494),(-446,-456,0x86b392),(-444,-410,0xe58a3c),(-437,-408,0xcfc9bb),(-452,-403,0xd8c9a8),(-535,-487,0xe9a04e),(-546,-452,0xe9a04e,5),(-382,-455,0xb5452f),(-383,-454,0xb5452f),(-374,-412,0x5aa7a0),(-360,-421,0xe8dcc0),(-346,-471,0xe6e4de),(-345,-471,0xe6e4de),(-332,-427,0xe9dfc4),(-318,-424,0xd9cdb0),(-237,-435,0xe2d8c4),(-236,-433,0xe2d8c4),(-251,-438,0xe6e3dc),(-154,-439,0xece8dc),(-108,-366,0xcfcdc6),(-69,-366,0xdcdad2),(-67,-367,0xdcdad2),(-67,-327,0xd0cdc6),(-66,-327,0xd0cdc6),(1,-338,0xd9cdb8),(7,-325,0xd9cdb8),(12,-316,0xe8e4da),
 # Rua General Glicério
 (-606,619,0xe9e5da),(-606,636,0xeeebe2),(-613,636,0xeeebe2),(-611,649,0xd9cdb6),(-614,707,0xe2907c),(-612,707,0xe2907c),(-612,724,0xddd3bf),(-615,741,0xe8e2d4),(-613,738,0xe8e2d4),(-619,762,0xe8e2d2),(-612,804,0xeeeef0),(-670,813,0xdcdcd8),(-670,817,0xdcdcd8),(-612,826,0xd8d0c0),(-592,831,0xe4e6e2),(-591,829,0xe4e6e2),
 # Largo do Machado
 (876,-361,0xe0d6c0),(878,-360,0xe0d6c0),(914,-372,0xe0d6c0),(938,-383,0xe8e2d2),(881,-528,0xdba59c,10),(888,-512,0xdba59c,10),(850,-508,0xe6dcc8),(832,-502,0xe4dccc),(792,-489,0xe9e4d8),
 # Praça São Salvador
 (678,22,0xeadad6),(678,24,0xeadad6),(665,28,0xe8e6e0),(640,0,0xe9d98a,5),(626,-17,0xe6c4bc,5),(763,-96,0xb5433c),(782,-94,0xb5433c),(762,-81,0xb5433c),(770,-70,0xb5433c),(774,3,0xe6dfcf),(774,4,0xe6dfcf),(707,-106,0xa9d3b8,5),(717,-109,0xe6e2d6),(718,-108,0xe6e2d6),
 # Rua das Laranjeiras, do Largo do Machado até a Pereira da Silva
 (111,-92,0xe6e6e2),(81,-172,0xe2dccb),(410,-189,0xa8d6c6),(425,-198,0xe6d9bc),(397,-253,0xe4d8bc,10),(548,-248,0xe8e4d6),(504,-284,0x2f55a8,5),(511,-291,0xb9b9b6),(663,-226,0xe4e2dc),(633,-335,0xe6d8cc),(642,-355,0xe8e8e4),(649,-337,0xe8e8e4),
 # casas em volta de casa (Pereira da Silva, João Coqueiro, Alfredo Modrach, Tavares Bastos)
 (-476,-395,0xe2b84e,5),(-416,-482,0xd9a83c),(-420,-391,0xb8b2a6),(-424,-410,0xe6e4de),(-391,-411,0xe6dcc0),(-423,-562,0xd9705c),(-301,-477,0xe08a78,5)]
import os
_fx=AQUI+'dados/fach.txt'   # mais cores vistas na rua: uma por linha, "x,z,cor[,estilo]"
if os.path.exists(_fx):
    for l in open(_fx):
        l=l.split('#')[0].strip()
        if l: p=l.split(','); FACH.append((float(p[0]),float(p[1]),int(p[2],16))+((int(p[3]),) if len(p)>3 else ()))
VISTO={}
for fx,fz,fc,*fs in FACH:
    hit=[i for i,o in enumerate(out) if math.hypot(o[0].centroid.x-fx,o[0].centroid.y-fz)<4]
    if not hit: print('fachada sem prédio',fx,fz)
    for i in hit:
        VISTO[i]=fc
        if fs: o=out[i]; out[i]=(o[0],o[1],fs[0])+tuple(o[3:])
print('fachadas vistas',len(VISTO))
J={'v':2,'k':K,'fonte':'Ruas © colaboradores do OpenStreetMap (ODbL); prédios, relevo e foto aérea: Prefeitura do Rio / IPP (DATA.RIO)','area':[X0,Z0,X1,Z1],'relevo':{'x0':X0,'z0':Z0,'passo':STEP,'w':len(hx),'h':len(hz)},
 'limite':e(POLY.exterior.coords[:-1]),'nomes':names,
 'ruas':[[r['k'],round(r['w'],1),ni.get(r['n'],-1),r['t'],int(r['ow']),int(r['lanes']),e(r['ls'].coords)] for r in roads],
 'predios':[[s,int(l),e(p.exterior.coords[:-1]),round(al*10),int(red),rgb[0]*256+rgb[1]*16+rgb[2]]+([VISTO[i]] if i in VISTO else []) for i,(p,l,s,al,red,rgb) in enumerate(out)],
 'arv':[[round(x*2),round(z*2),round(s*20),k] for x,z,s,k in trees],'carros':[[round(x*10),round(z*10),round(a*100)] for x,z,a in cars],'postes':[e(l) for l in poles],
 'quadras':[[sp,e(p.exterior.coords[:-1])] for sp,p in pitch if pP.intersects(p)],'cruz':[[round(x),round(z)] for x,z in cross if pP.contains(Point(x,z))],
 'lugares':{k:[round(v[0]*K,1),round(v[1]*K,1)] for k,v in LMK.items()},
 'lago':[e([u(p) for p in a['p'][:-1]]) for a in A if a['k']=='natural:water' and pP.intersects(Polygon([u(p) for p in a['p']]))],
 'rio':[e([u(p) for p in a['p']]) for a in A if a['k'].startswith('waterway') and a['tun'] in('','no') and pP.intersects(LineString([u(p) for p in a['p']]))],
 'tunel':[e([u(p) for p in h['p']][:1]+[u(p) for p in h['p']][-1:]) for h in H if h['tun']=='yes' and h['t'] in('primary','trunk','motorway','secondary') and pW.intersects(LineString([u(p) for p in h['p']]))],
 'praca':{n:e(max([Polygon([u(p) for p in a['p']]) for a in A if a['n']==n and 'park' in a['k']],key=lambda g:g.area).exterior.coords[:-1]) for n in('Praça São Salvador','Largo do Machado','Praça do Choro')},
 'igreja':e([u(p) for b in B if b['n'].startswith('Igreja Matriz') for p in b['p'][:-1]])}
print('lotes baixados',nlt,'de',len(LOTE)); import arq_dados; arq_dados.aplicar(J,e); J['predios']=[b_ for b_ in J['predios'] if not(1262<b_[2][0]/10<1288 and -1651<b_[2][1]/10<-1607) and not(1344<b_[2][0]/10<1364 and -1618<b_[2][1]/10<-1604 and b_[3]==48)]  # a igreja do Outeiro vem pronta de outeiro.js
# ---- vilas, becos e escadinhas do mapa que o contorno da prefeitura tapava: abre a passagem nos prédios baixos (nos altos, só quando raspa a quina) ----
def _u(d):
    x=z=0; o=[]
    for i in range(0,len(d),2): x+=d[i]; z+=d[i+1]; o.append((x/10,z/10))
    return o
_pas=[(r['ls'],max(1.5,r['w']/2+.25)) for r in roads if r['k'] in(1,3,5) and not r.get('cond') and not r['n'].startswith('Galeria') and r['n']!='Catete 228']
# prédio genérico que entra num prédio com ficha perde o pedaço repetido (senão as duas paredes piscam uma por cima da outra)
_fg=[g_ for g_,b in((Polygon(_u(b[2])).buffer(0),b) for b in J['predios'] if len(b)>7 and len(b[2])>5) if not(g_.area>5000 and b[1]<4)]; _fT=STRtree(_fg); _nv=[]; _cp=0
for b in J['predios']:
    if len(b)>7 or b[3]<0 or len(b[2])<6: _nv.append(b); continue
    g_=Polygon(_u(b[2])).buffer(0); ii=[i for i in _fT.query(g_) if _fg[i].intersection(g_).area>max(4,g_.area*.02)]
    if not ii: _nv.append(b); continue
    d_=g_.difference(unary_union([_fg[i].buffer(.25,join_style=2) for i in ii])).buffer(-.8,join_style=2).buffer(.8,join_style=2); _cp+=1
    for p in(d_.geoms if hasattr(d_,'geoms') else [d_]):
        if p.geom_type=='Polygon' and p.area>max(16,g_.area*.12): _nv.append(b[:2]+[e(list(Polygon(p.exterior).simplify(.3).exterior.coords)[:-1])]+b[3:])
print('repetidos aparados nas fichas',_cp,len(J['predios']),'->',len(_nv)); J['predios']=_nv
_mg=[(Polygon([(-600,-560),(-400,-560),(-400,-380),(-600,-380)]))]   # em volta de casa e do Liceu tudo foi desenhado à mão
_bf=[l.buffer(w_,cap_style=2) for l,w_ in _pas]; _pt=STRtree(_bf); novo=[]; nab=nqu=0
for b in J['predios']:
    q=_u(b[2]); g=Polygon(q).buffer(0) if len(q)>2 else None
    if g is None or g.is_empty or b[3]<0 or b[0] in(10,12) or any(m_.contains(g.centroid) for m_ in _mg): novo.append(b); continue
    ii=[i for i in _pt.query(g) if _bf[i].intersects(g) and _pas[i][0].intersection(g).length>1]
    if not ii: novo.append(b); continue
    baixo=b[1]<=4; arq=len(b)>7 and b[7] is not None
    d=g.difference(unary_union([_bf[i] for i in ii])); ps=[p for p in(d.geoms if hasattr(d,'geoms') else [d]) if p.geom_type=='Polygon' and not p.is_empty]
    ps=[p for p in(q_.buffer(-.7,join_style=2).buffer(.7,join_style=2) for q_ in ps) for p in(p.geoms if hasattr(p,'geoms') else [p]) if p.area>14]
    if not ps: novo.append(b); continue
    ps.sort(key=lambda p:-p.area); tot=sum(p.area for p in ps)
    if arq or not baixo:
        if ps[0].area<g.area*.88: novo.append(b); continue
        ps=ps[:1]; nqu+=1
    elif tot<g.area*.45: novo.append(b); continue
    else: nab+=1
    for p in ps: novo.append(b[:2]+[e(list(Polygon(p.exterior).simplify(.3).exterior.coords)[:-1])]+b[3:])
print('passagens abertas em',nab,'prédios baixos; quinas aparadas',nqu,'; prédios',len(J['predios']),'->',len(novo)); J['predios']=novo
for b in novo:   # dente de 4 m no meio da fachada partia a frente do prédio em duas
    if len(b)>7 and b[7] is not None and J['arq'][b[7]]['n'].startswith('SV prédio verde-água de caixas'): b[2]=e([(1101,651),(1108,621),(1044,606),(1037,635)])
# duas fichas no mesmo lugar (a planta repete o contorno, com andares diferentes): a mais baixa perde o pedaço comum, senão as paredes piscam uma na outra
_ix=[i for i,b in enumerate(novo) if len(b)>7 and b[7] is not None and len(b[2])>5 and not J['arq'][b[7]]['n'][0].isdigit() and not J['arq'][b[7]]['n'].startswith(('Liceu','casa','pr','condom'))]
_ix=[i for i in _ix if not(lambda c:-620<c.x<-380 and -620<c.y<-330)(Polygon(_u(novo[i][2])).buffer(0).centroid)]
_gx={i:Polygon(_u(novo[i][2])).buffer(0) for i in _ix}; _mt=set(); _apr=[]
for k_,i in enumerate(_ix):
    for j in _ix[k_+1:]:
        if i in _mt or j in _mt or not _gx[i].intersects(_gx[j]): continue
        ar=_gx[i].intersection(_gx[j]).area; mn=min(_gx[i].area,_gx[j].area)
        if ar<max(10,mn*.1) or max(_gx[i].area,_gx[j].area)>9000: continue
        lo,hi=(i,j) if (novo[i][1],_gx[i].area)<(novo[j][1],_gx[j].area) else (j,i)
        frente=lambda q,g_:g_.exterior.distance(Point(J['arq'][novo[q][7]]['fx'],J['arq'][novo[q][7]]['fz']))<1.2
        ok_=False
        for a_,b_ in((lo,hi),(hi,lo)):
            d_=_gx[a_].difference(_gx[b_].buffer(.08,join_style=2)).buffer(-1,join_style=2).buffer(1,join_style=2)
            d_=max(d_.geoms,key=lambda q:q.area) if hasattr(d_,'geoms') and len(d_.geoms) else d_
            if d_.is_empty or d_.geom_type!='Polygon' or d_.area<_gx[a_].area*.3: continue
            d_=Polygon(d_.exterior).simplify(.3)
            if not frente(a_,d_): continue
            _gx[a_]=d_; novo[a_][2]=e(list(d_.exterior.coords)[:-1]); ok_=True; _apr.append(J['arq'][novo[a_][7]]['n']); break
        if not ok_: # um cabe no outro: fica o maior; em empate de tamanho, o mais alto
            fora_=i if _gx[i].area<_gx[j].area else j; _mt.add(fora_); _apr.append('SAI '+J['arq'][novo[fora_][7]]['n']+' <- '+J['arq'][novo[j if fora_==i else i][7]]['n'])
novo[:]=[b for i,b in enumerate(novo) if i not in _mt]
print('fichas sobrepostas acertadas',len(_apr)); [print('  ',q) for q in _apr]
# a planta desenha o mesmo prédio em camadas (contorno geral, corpo, caixa d'água), uma dentro da outra: a de dentro que não passa da altura da de fora sai; a que passa fica um tico recuada e com a mesma cor
_gi=[i for i,b in enumerate(novo) if not(len(b)>7 and b[7] is not None) and b[3]>0 and len(b[2])>5 and b[0] not in(8,9,10)]
_gp={i:Polygon(_u(novo[i][2])).buffer(0) for i in _gi}; _gi=[i for i in _gi if _gp[i].area>9 and not any(m_.contains(_gp[i].centroid) for m_ in _mg)]
_gi.sort(key=lambda i:-_gp[i].area); _gT=STRtree([_gp[i] for i in _gi]); _foi=set(); _pai={}; _n1=_n2=0
for k_,i in enumerate(_gi):
    maes=[_gi[q] for q in sorted(_gT.query(_gp[i])) if q<k_ and _gi[q] not in _foi and _gp[_gi[q]].intersection(_gp[i]).area>_gp[i].area*.86]
    if not maes: continue
    if any(novo[m_][3]>=novo[i][3]-9 for m_ in maes): _foi.add(i); _n1+=1; continue
    m_=maes[0]; _pai[i]=_pai.get(m_,m_); d_=_gp[i].buffer(-.18,join_style=2)
    if d_.geom_type=='Polygon' and d_.area>8: novo[i][2]=e(list(d_.exterior.simplify(.05).coords)[:-1]); _n2+=1
_WC=[0xe9e4d6,0xeed6a4,0xdfe6e6,0xb9d0dc,0xece8dc,0xd9c6a2,0xf4eddd,0xc7d6b8,0xe4b48c,0xd6cfc0,0xe2d8c4,0xe8d9a8]
for i,m_ in _pai.items():
    if i in _foi or novo[m_][1]<4: continue   # embasamento baixo tem cara própria
    c_=novo[m_][6] if len(novo[m_])>6 and novo[m_][6] else _WC[int(abs(math.sin(_gp[m_].centroid.x*3.1+_gp[m_].centroid.y*1.7))*997)%len(_WC)]
    for q in(i,m_):
        if len(novo[q])>6: novo[q][6]=c_
        else: novo[q].append(c_)
        if q==i: novo[q][0]=novo[m_][0]
novo[:]=[b for i,b in enumerate(novo) if i not in _foi]
print('camadas repetidas fora',_n1,'recuadas',_n2,'prédios',len(novo))
# depois dos recortes, a frente pode ter sobrado num pedaço curto da parede: passa para o pedaço mais comprido que olha para o mesmo lado
_nf=0
for b in novo:
    if not(len(b)>7 and b[7] is not None) or len(b[2])<6: continue
    f_=J['arq'][b[7]]
    if f_['n'][0].isdigit() or f_['n'].startswith(('Liceu','casa','pr','condom','Museu')) or 'nx' not in f_: continue
    q=_u(b[2]); g_=Polygon(q).buffer(0); L_=[]
    for a_,c_ in zip(q,q[1:]+q[:1]):
        l_=math.hypot(c_[0]-a_[0],c_[1]-a_[1])
        if l_<2: continue
        mx,mz=(a_[0]+c_[0])/2,(a_[1]+c_[1])/2; nx,nz=(c_[1]-a_[1])/l_,-(c_[0]-a_[0])/l_
        if g_.contains(Point(mx+nx*.3,mz+nz*.3)): nx,nz=-nx,-nz
        L_.append((math.hypot(mx-f_['fx'],mz-f_['fz']),l_,mx,mz,nx,nz))
    if not L_: continue
    at=min(L_); bons=[k for k in L_ if k[4]*f_['nx']+k[5]*f_['nz']>.9 and abs((k[2]-f_['fx'])*f_['nx']+(k[3]-f_['fz'])*f_['nz'])<7]
    if not bons: continue
    me=max(bons,key=lambda k:k[1])
    if at[1]<9 and me[1]>max(8,at[1]*1.5):
        _nf+=1; print('  frente no pedaço comprido:',f_['n'],round(at[1],1),'->',round(me[1],1)); f_['fx'],f_['fz'],f_['nx'],f_['nz']=round(me[2],1),round(me[3],1),round(me[4],4),round(me[5],4)
_pg=[Polygon(_u(b[2])).buffer(0) for b in novo if len(b[2])>5]; _pgT=STRtree(_pg)
_ok=lambda c:all(_pg[i].distance(Point(c[0]/10,c[1]/10))>1.9 for i in _pgT.query(Point(c[0]/10,c[1]/10).buffer(2)))
J['carros']+=[[round(x*10),11255,0] for x in(-661,-656.4,-651.8,-647.2)]   # vagas na ilha da rodinha da General Glicério
_iso=0
for b in J['predios']:   # quiosque e guarita soltos na calçada vinham com altura de prédio
    if b[1]>=2 and b[3]>0 and len(b)<8 and len(b[2])>5:
        g_=Polygon(_u(b[2])).buffer(0)
        if g_.area<26 and all(_pg[i].distance(g_)>1.5 or _pg[i].equals(g_) or _pg[i].intersection(g_).area>g_.area*.5 and _pg[i].area<30 for i in _pgT.query(g_.buffer(2))): b[1]=1; b[3]=26; _iso+=1
print('quiosques baixados',_iso)
# Rua Paissandu: as duas fileiras de palmeiras-imperiais (altura e distância estimadas pelas fotos da rua)
_pl=unary_union([r['ls'] for r in roads if r['n']=='Rua Paissandu']); _w=max(r['w'] for r in roads if r['n']=='Rua Paissandu')
_rd=[(r['ls'],r['w']) for r in roads if r['k'] in(0,4) and r['n']!='Rua Paissandu']; _rT=STRtree([l for l,_ in _rd])
J['arv']=[a for a in J['arv'] if _pl.distance(Point(a[0]/2,a[1]/2))>_w/2+4.5]; _im=[]
for l in (_pl.geoms if hasattr(_pl,'geoms') else [_pl]):
    s_=7
    while s_<l.length-5:
        p,q=l.interpolate(s_),l.interpolate(s_+.5); L_=math.hypot(q.x-p.x,q.y-p.y); s_+=15
        for d_ in(-1,1):
            x,z=p.x-(q.y-p.y)/L_*d_*(_w/2+1.5),p.y+(q.x-p.x)/L_*d_*(_w/2+1.5); P_=Point(x,z)
            if any(_rd[i][0].distance(P_)<_rd[i][1]/2+2 for i in _rT.query(P_.buffer(12))) or any(_pg[i].distance(P_)<1.6 for i in _pgT.query(P_.buffer(3))) or any(math.hypot(x-a[0],z-a[1])<7 for a in _im): continue
            _im.append([round(x,1),round(z,1)])
J['imperiais']=_im; print('palmeiras-imperiais da Paissandu',len(_im))
n_=len(J['carros']); J['carros']=[c for c in J['carros'] if _ok(c)]
def _asf(x,z,f): return any(cb[k].distance(Point(x,z))<=0 and cb[k].exterior.distance(Point(x,z))>f for k in CT.query(Point(x,z)))
J['arv']=[a for a in J['arv'] if not(1106<a[0]/2<1123 and -1249<a[1]/2<-1229)] # na frente da igreja do Catete
J["arv"]=[a for a in J["arv"] if not((1282<a[0]/2<1293 and -1606<a[1]/2<-1587) or (1241<a[0]/2<1266 and -1664<a[1]/2<-1650) or (1296<a[0]/2<1306 and -1660<a[1]/2<-1645))]
J["arv"]=[a for a in J["arv"] if not(1257<a[0]/2<1306 and -1662<a[1]/2<-1602)] # adro do Outeiro da Glória
m_=len(J['arv']); J['arv']=[a for a in J['arv'] if not(_asf(a[0]/2,a[1]/2,-.1) or any(_pas[i][0].distance(Point(a[0]/2,a[1]/2))<.9 for i in _pt.query(Point(a[0]/2,a[1]/2))))]
print('carros dentro de prédio',n_-len(J['carros']),'; árvores no asfalto ou no meio da passagem',m_-len(J['arv']))
# árvores e carros: na cidade de antes ficam exatamente onde estavam (o sorteio não pode mudar quando a área cresce); o sorteio novo vale só no pedaço novo
_RUS=[(1570,-1475),(1634,-1475),(1634,-1185),(1566,-1185)]; _RUP=[(1596,-1384),(1618,-1380),(1614,-1300),(1594,-1304)]
_b=json.load(open(AQUI+'dados/base_50.json')); _x=_z=0; _lp=[]
for _i in range(0,len(_b['limite']),2): _x+=_b['limite'][_i]; _z+=_b['limite'][_i+1]; _lp.append((_x/10,_z/10))
_L0=Polygon(_lp).buffer(0); _E=prep(POLY.difference(_L0.buffer(3))); _N0=prep(POLY.buffer(170).difference(_L0.buffer(170)))
for _k,_d in(('arv',2),('carros',10)):
    _q=lambda a:Point(a[0]/_d,a[1]/_d)
    J[_k]=[a for a in _b[_k] if not _E.contains(_q(a))]+[a for a in J[_k] if _E.contains(_q(a)) or _N0.contains(_q(a)) and not _E.contains(_q(a)) and _q(a).y<-600]; print(_k,len(J[_k]))
J['carros']=[a for a in J['carros'] if math.hypot(a[0]/10-1289,a[1]/10+1590)>8]  # pé da escada dos fundos do Outeiro
_rr=_rm.Random(72); _rs=Polygon(_RUS); _rp=Polygon(_RUP).buffer(3); _st=[r['ls'].buffer(r['w']/2+3.2) for r in street if r['ls'].distance(_rs)<9]; _bd=[p for p,*_ in out if p.distance(_rs)<9]; _nv=[(a[0]/2,a[1]/2) for a in J['arv'] if _rs.buffer(12).contains(Point(a[0]/2,a[1]/2))]; _n0=len(_nv)
for _ in range(9000):   # copas fechadas da praça do Russel
    _x,_z=_rr.uniform(1566,1634),_rr.uniform(-1475,-1185); _q=Point(_x,_z)
    if not _rs.contains(_q) or _rp.contains(_q) or any(b.contains(_q) for b in _st) or any(b.distance(_q)<5 for b in _bd) or any(math.hypot(_x-u,_z-v)<9.2 for u,v in _nv): continue
    _nv.append((_x,_z)); J['arv'].append([round(_x*2),round(_z*2),_rr.choice([17,19,20,22]),_rr.choice('ffgg')])
print('praça do Russel: árvores novas',len(_nv)-_n0,'já havia',_n0)
J['arv']=[a for a in J['arv'] if not(1300<a[0]/2<1368 and abs((a[0]/2-1314.6)*.4062+(a[1]/2+1593.9)*.9138)<7)]  # faixa do bondinho
J['predios']=[b for b in J['predios'] if not(b[2][0]==19790 or (abs(b[2][0]/10-1979)<1.5 and abs(b[2][1]/10-300)<1.5))]   # pavilhão da ponta: feito em aterro2.js
# Aterro pela foto aérea (30/12): campos sem árvore dentro, quadras de cimento, terra batida, coqueiros na beira da praia
def _und(c):
    p=[];x=z=0
    for i in range(0,len(c),2): x+=c[i]/10; z+=c[i+1]/10; p.append((x,z))
    return p
_q2=[]
for sp_,c_ in J['quadras']:
    p_=_und(c_); mx_=sum(p[0] for p in p_)/len(p_); mz_=sum(p[1] for p in p_)/len(p_)
    if sp_=='soccer' and ((1780<mx_<1850 and -815<mz_<-725) or (1550<mx_<1586 and -70<mz_<-20)): continue   # na foto é areia da praia e campo de terra
    if mx_>1620 and -900<mz_<-540 and sp_ in('soccer','basketball'): sp_='cinza_basketball'
    _q2.append([sp_,c_])
J['quadras']=_q2
_pit=prep(unary_union([Polygon(_und(c_)).buffer(0) for sp_,c_ in _q2 if len(c_)>7]).buffer(2.6)); _tq=Polygon([(1748,-1034),(1802,-1020),(1797,-948),(1740,-962)]); _pc=unary_union([Point(1536,-641).buffer(17),Point(1617,493).buffer(17),Polygon([(1917,670),(1936,670),(1966,704),(1917,740)]),Polygon([(1938,268),(2030,360),(2002,390),(1912,298)])])
_n=len(J['arv']); J['arv']=[a for a in J['arv'] if not(_pit.contains(Point(a[0]/2,a[1]/2)) or _tq.contains(Point(a[0]/2,a[1]/2)) or _pc.contains(Point(a[0]/2,a[1]/2)))]
_dw=ndi.distance_transform_edt(1-water)*R; J['arv']=[a for a in J['arv'] if not(a[0]/2>1500 and _dw[min(rh-1,max(0,int((a[1]/2-Z0)/R))),min(rw-1,max(0,int((a[0]/2-X0)/R)))]<4)]
_ds=ndi.distance_transform_edt(1-sand)*R; _rc=_rm.Random(30); _nc=0
for a in J['arv']:
    x_,z_=a[0]/2,a[1]/2
    if x_>1580 and -1300<z_<140 and _ds[min(rh-1,max(0,int((z_-Z0)/R))),min(rw-1,max(0,int((x_-X0)/R)))]<46 and _rc.random()<.72: a[2]=_rc.choice([18,20,21,23]); a[3]='c'; _nc+=1
print('aterro: árvores tiradas dos campos',_n-len(J['arv']),'coqueiros',_nc)
for x0_,z0_,x1_,z1_,w_ in((1572,-934,1572,-884,24),(1821,-1096,1829,-1082,40),(1793,-812,1796,-804,22),(1571,-733,1575,-731,32),(1530,-652,1542,-630,36),(1528,-778,1535,-762,26),(1650,-516,1652,-510,14),(1571,-64,1566,-24,22),(1888,-1226,1892,-1216,20),(1912,-1238,1918,-1230,14),(1948,-1406,1952,-1398,14),(1724,198,1748,216,42),(1670,142,1676,146,22),(1614,490,1620,497,32)):
    J['ruas'].append([5,w_,-1,'path',0,0,e([(x0_,z0_),(x1_,z1_)])])   # terra batida
J['arv']=[t for t in J['arv'] if not(-2<(t[0]/2-1363)*.6875-(t[1]/2-1088.3)*.7262<69 and -1<(t[0]/2-1363)*.7262+(t[1]/2-1088.3)*.6875<6.4)]  # varanda do casarão
# --- ciclovia do Aterro com a largura de verdade (uns 5 m) e árvores com tronco no lugar das moitas ---
_cv=[r for r in J['ruas'] if r[3]=='cycleway' and r[2]>=0 and 'Garrincha' in J['nomes'][r[2]]]
for r in _cv: r[1]=6
def _pts(c):
    x=z=0;o=[]
    for i in range(0,len(c),2): x+=c[i];z+=c[i+1];o.append((x/10,z/10))
    return o
_cl=unary_union([LineString(_pts(r[6])) for r in _cv]).buffer(4.6)
_vias=unary_union([LineString(_pts(r[6])).buffer(r[1]/2+1.8) for r in J['ruas'] if r[0]!=2 and max(q[0] for q in _pts(r[6]))>1480 and len(r[6])>3])
_ra=_rm.Random(65); _nova=[]; _nm=0
_SX,_SZ=1846.3,-1215
def _emPista(x,z): return abs(x-_SX)<31 and abs(z-_SZ)<57
for a_ in J['arv']:
    x_,z_=a_[0]/2,a_[1]/2
    if x_>1480 and z_<640:
        if _cl.contains(Point(x_,z_)): continue
        if 1778<x_<1900 and -1300<z_<-1100 and a_[3]!='c': continue      # em volta da pista: refeito abaixo
        if a_[3]=='m':
            _nm+=1
            if _ra.random()<.42 or _vias.contains(Point(x_,z_)): continue
            _nova.append([a_[0],a_[1],_ra.choice([20,22,24,26,28]),'a' if _ra.random()<.85 else 'f']); continue
        if a_[3]=='c' and abs(x_-_SX)<130 and abs(z_-_SZ)<150: a_=[a_[0],a_[1],_ra.choice([25,27,29,31]),'c']
    _nova.append(a_)
# copiado da imagem de satélite: amendoeiras em volta, a figueira grande a leste e o bosque ao sul
_ps=[]
def _planta(x0,x1,z0,z1,sp,n,tipos,tam):
    for _ in range(n*40):
        if n<=0: return
        x_,z_=_ra.uniform(x0,x1),_ra.uniform(z0,z1); q_=Point(x_,z_)
        if _emPista(x_,z_) or _cl.contains(q_) or _vias.contains(q_) or any(math.hypot(x_-u,z_-v)<sp for u,v in _ps): continue
        _ps.append((x_,z_)); _nova.append([round(x_*2),round(z_*2),_ra.choice(tam),_ra.choice(tipos)]); n-=1
_ps.append((1888,-1228)); _nova.append([3776,-2456,34,'f'])
_planta(1822,1884,-1294,-1273,8,14,'a',[28,30,32,34]); _planta(1879,1894,-1262,-1168,9,8,'a',[27,30,33]); _planta(1799,1815,-1262,-1168,7,13,'a',[21,24,27])
_planta(1812,1862,-1157,-1104,8.5,20,'aaaf',[30,33,36]); _planta(1864,1914,-1165,-1104,9,18,'aaaf',[30,33,36]); _planta(1782,1810,-1165,-1104,9,9,'aaf',[29,32,35])
print('moitas do Aterro trocadas',_nm,'árvores em volta da pista',len(_ps)); J['arv']=_nova
for x0_,z0_,x1_,z1_,w_ in((1818,-1264,1818,-1160,7),(1879,-1266,1880,-1160,11),(1820,-1269,1876,-1269,9),(1816,-1158,1884,-1158,11),(1884,-1212,1906,-1206,14)): J['ruas'].append([5,w_,-1,'path',0,0,e([(x0_,z0_),(x1_,z1_)])])
# --- moitas sem tronco perto de rua, caminho ou dentro dos parques viram árvore; o fundo da mata fica como está ---
from shapely.strtree import STRtree as _STR
_rl=[LineString(_pts(r[6])) for r in J['ruas'] if len(r[6])>3]; _tr=_STR(_rl); _lm=Polygon(_pts(J['limite'])); _rb=_rm.Random(66); _nb=_ns=0; _nv2=[]
for a_ in J['arv']:
    if a_[3]=='m':
        q_=Point(a_[0]/2,a_[1]/2)
        if _lm.contains(q_):
            d_=q_.distance(_rl[_tr.nearest(q_)])
            if d_<26:
                if _rb.random()<.22: _ns+=1; continue
                _nb+=1; _nv2.append([a_[0],a_[1],_rb.choice([18,20,22,24,26]),_rb.choices(['a','g','f'],[62,28,10])[0]]); continue
    _nv2.append(a_)
J['arv']=_nv2; print('moitas da cidade trocadas',_nb,'tiradas',_ns)
# --- árvore colada em prédio atravessava varanda ---
def _pol(b_):
    o=_pts(b_[2]); return Polygon(o).buffer(0) if len(o)>2 else None
_pp=[q for q in (_pol(b_) for b_ in J['predios']) if q is not None and not q.is_empty]; _tp=_STR(_pp); _n0=len(J['arv'])
_rw=[(l,r[1]/2) for l,r in zip([LineString(_pts(r[6])) for r in J['ruas'] if len(r[6])>3],[r for r in J['ruas'] if len(r[6])>3])]; _tw=_STR([l for l,_ in _rw]); _mv=0; _nv3=[]
def _dp(q): return q.distance(_pp[_tp.nearest(q)])
def _livre(q): return _dp(q)>2.5 and all(_rw[n][0].distance(q)>_rw[n][1]+.5 for n in _tw.query(q.buffer(12)))
for a_ in J['arv']:
    q_=Point(a_[0]/2,a_[1]/2)
    if a_[3]=='m' or not _lm.contains(q_) or _dp(q_)>2.4: _nv3.append(a_); continue
    ach=None
    for d_ in(1,2,3,4,5.5):
        for t_ in range(12):
            c_=Point(round((q_.x+d_*math.cos(t_*math.pi/6))*2)/2,round((q_.y+d_*math.sin(t_*math.pi/6))*2)/2)
            if _livre(c_): ach=c_; break
        if ach: break
    if ach: _mv+=1; _nv3.append([round(ach.x*2),round(ach.y*2),a_[2],a_[3]])
    elif _dp(q_)>1.4: _nv3.append(a_)
J['arv']=_nv3
print('árvores coladas em prédio: afastadas',_mv,'tiradas',_n0-len(J['arv']))
J['arv']=[a_ for a_ in J['arv'] if not(935<a_[0]/2<972 and -181<a_[1]/2<-154)] # igreja de pedra da Conde de Baependi
# pracinha da Cardoso Júnior (Aparício Borges): terra batida e amendoeiras em volta
J['arv']=[a_ for a_ in J['arv'] if not(-251<a_[0]/2<-231 and 477<a_[1]/2<495)]+[[round(x*2),round(z*2),s_,'a'] for x,z,s_ in((-250,478.5,24),(-251,489,22),(-241,477.5,26),(-231.5,479,24),(-230.5,489,25),(-240,495.5,23))]
J['ruas'].append([5,13,-1,'path',0,0,e([(-246,482),(-236,489)])])
J['arv']+=[[1830,1552,15,'c'],[1831,1566,17,'c']]  # palmeiras da capela gótica
def _cen(b):
    x=z=0;o=[]
    for i in range(0,len(b[2]),2): x+=b[2][i];z+=b[2][i+1];o.append((x/10,z/10))
    return Polygon(o).centroid if len(o)>2 else Point(0,0)
_ce=[i for i,a in enumerate(J['arq']) if a['n']=='PB colégio branco ao lado da basílica'][0]; _cb=[b for b in J['predios'] if len(b)>7 and b[7]==_ce][0]
for _b in J['predios']:
    if len(_b)<=7 or _b[7] is None:
        _c=_cen(_b)
        if abs(_c.x-472)<6 and abs(_c.y-1182)<6 and _b[3]>150 and _b[1]==6: J['arq'].append(dict(J['arq'][_ce],n='PB colégio branco, ala da frente',fx=476.5,fz=1168.5,nx=.3278,nz=-.9448,g=4)); _b[6:]=list(_cb[6:7])+[len(J['arq'])-1]; print('ala da frente do colégio')
assert max(r[1] for r in J['ruas'])<60,'rua ou caminho largo demais: cobre os parques de pedra'
# beco do Pereirão que sobe para o morrinho: vão de pouco mais de 1 m entre duas casinhas, o boneco enganchava; aparadas para ~4 m
from shapely.geometry import Polygon as _Pg, LineString as _Ls
_bc=_Ls([(-712,-431),(-717,-440.5),(-722,-450)]).buffer(2.1)
for p_ in J['predios']:
    if not(-7300<p_[2][0]<-6900 and -4600<p_[2][1]<-4300): continue
    x_=z_=0; q_=[]
    for k_ in range(0,len(p_[2]),2): x_+=p_[2][k_]; z_+=p_[2][k_+1]; q_.append((x_/10,z_/10))
    g_=_Pg(q_).buffer(0)
    if g_.intersection(_bc).area>.05:
        g_=g_.difference(_bc); g_=max(g_.geoms,key=lambda k:k.area) if hasattr(g_,'geoms') else g_
        print('beco aparado',round(_Pg(q_).area),'->',round(g_.area)); p_[2]=e(list(g_.simplify(.3).exterior.coords)[:-1])
json.dump(J,open(OUT+'bairro.json','w'),separators=(',',':'),ensure_ascii=False); print('json KB',os.path.getsize(OUT+'bairro.json')//1024)
# máscara: R verde, G praça de pedra portuguesa, B areia; e o mar em separado (no alfa invertido não dá: usa imagem própria)
green=((veg|(green&(gx>1230*K)))&(1-plaza)).astype(np.uint8); green=cv2.morphologyEx(green,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); osmg=np.zeros_like(green)
for g_ in greens: cv2.fillPoly(osmg,[pt(list(g_.exterior.coords))],1) if g_.geom_type=='Polygon' else None
rdm=np.zeros_like(green)
for r in street: cv2.polylines(rdm,[pt(list(r['ls'].coords))],False,1,max(1,int(round((r['w']+7.4)/R))))
green=(green&(1-(rdm&(1-osmg)))).astype(np.uint8)
# recuo dos prédios na cidade é piso, não gramado: copa de árvore vista de cima parecia grama. Mato do morro e parques ficam.
bdm=np.zeros_like(green); rda=np.zeros_like(green)
for p,l,s,al,red,rgb in out: cv2.fillPoly(bdm,[pt(list(p.exterior.coords))],1)
for r in street: cv2.polylines(rda,[pt(list(r['ls'].coords))],False,1,max(1,int(round(r['w']/R))))
dbd=ndi.distance_transform_edt(1-bdm)*R; drd=ndi.distance_transform_edt(1-rda)*R
wd=cv2.dilate(wood,np.ones((3,3),np.uint8)); grandes=cv2.morphologyEx(green,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
grandes=cv2.dilate(grandes,np.ones((5,5),np.uint8))&green; alto=(ndi.zoom(hm,(rh/hm.shape[0],rw/hm.shape[1]),order=1)[:rh,:rw]>34*VS)
livre=(osmg>0)|(wd>0)|alto|(gx>1230*K); g0_=green.sum()
green=np.where(livre,green,grandes&((drd>16)|(dbd>13))&(dbd>3.2)).astype(np.uint8); print('verde de recuo que virou piso %d m2'%((int(g0_)-int(green.sum()))*R*R/K/K))
_g=np.zeros_like(green); cv2.fillPoly(_g,[pt(_RUS)],1); _p=np.zeros_like(green); cv2.fillPoly(_p,[pt(_RUP)],1)   # praça arborizada em frente à Rua do Russel, pela foto aérea
_m=(_g>0)&(np.array([[0]],np.uint8)==0)&(drd>3.4)&(dbd>4); green[_m&(_p==0)]=1; green[_m&(_p>0)]=0; plaza[_m&(_p>0)]=1
cv2.fillPoly(green,[pt([(1748.8, -963.5), (1766.2, -1028.2), (1795.2, -1020.5), (1777.8, -955.8)])],0)   # tanque dos barquinhos: sem capim
g2=cv2.GaussianBlur(cv2.medianBlur(green,3).astype(np.float32),(0,0),.9); p2=cv2.GaussianBlur(plaza.astype(np.float32),(0,0),1.0); s2=cv2.GaussianBlur(np.maximum(sand,water).astype(np.float32),(0,0),1.4)
cv2.imwrite(OUT+'bairro-chao.png',(np.round(np.dstack([s2,p2,g2])*8)*31.875).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])   # BGR -> R=verde G=praça B=areia

# mapinha
S=.42; mm=np.full((int((Z1-Z0)*S),int((X1-X0)*S),3),(226,236,240),np.uint8); q=lambda c: np.array([[(x-X0)*S*8,(z-Z0)*S*8] for x,z in c]).round().astype(np.int32)
rs=lambda a: cv2.resize(a,(mm.shape[1],mm.shape[0]),interpolation=cv2.INTER_AREA)>0
mm[rs(green)]=(166,222,178); mm[rs(veg)]=(166,222,178); mm[rs(((dens>.6)&(can>0)).astype(np.uint8))]=(140,200,150); mm[rs(sand)]=(170,226,246); mm[rs(water)]=(226,190,120); mm[rs(plaza)]=(190,215,235)
for p,l,s,*_ in out: cv2.fillPoly(mm,[q(p.exterior.coords)],(206,214,222) if s not in(8,9) else (150,180,225),cv2.LINE_AA,3)
for r in sorted(car,key=lambda r:r['w']): cv2.polylines(mm,[q(r['ls'].coords)],False,(255,255,255) if r['w']<13 else (130,205,255),max(1,int(r['w']*S)),cv2.LINE_AA,3)
[cv2.polylines(mm,[q(c_)],False,(130,205,255),int(w_*S),cv2.LINE_AA,3) for w_,c_ in((25,[(792.5,-446),(797,-433),(803.5,-416),(810,-398)]),(17,[(810,-398),(816,-386),(816,-373)]))]   # avenida entre o Largo e a igreja
o_=np.ones(mm.shape[:2],np.uint8); cv2.fillPoly(o_,[q(POLY.exterior.coords)],0,shift=3); f=(o_>0); mm[f]=(mm[f]*.45+np.array([216,214,206])*.55).astype(np.uint8)
cv2.polylines(mm,[q(POLY.exterior.coords)],True,(96,120,150),4,cv2.LINE_AA,3); cv2.imwrite(OUT+'bairro-mapa.png',mm); print(mm.shape)
