import re,os,numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__))+'/'
OLAT,OLNG=-22.9343,-43.1862
def ll(lat,lng): return ((lng-OLNG)*102520, -(lat-OLAT)*110760)   # metros: x leste, y sul
def dec(g):
    x=y=0; o=[]
    for p in g.split(' '):
        if not p: continue
        a,b=p.split(','); x+=int(a); y+=int(b); o.append((x/2,y/2))
    return o
B=[];H=[];A=[];N=[];T=[]
num=lambda s: float(s) if re.fullmatch(r'\d+(\.\d+)?',s or '') else None
for l in open(AQUI+'dados/bairro.osm.txt').read().split('\n'):
    f=l.split('|')
    if f[0]=='B': B.append(dict(lv=num(f[1]),h=num(f[2]),t=f[3],n=f[4],p=dec(f[5])))
    elif f[0]=='H': H.append(dict(t=f[1],n=f[2],lanes=num(f[3]),w=num(f[4]),s=f[5],ow=f[6],tun=f[7],br=f[8],layer=f[9],p=dec(f[10])))
    elif f[0]=='A': A.append(dict(k=f[1],n=f[2],sport=f[3],tun=f[4],p=dec(f[5])))
    elif f[0]=='N': N.append(dict(k=f[1],n=f[2],p=tuple(int(v)/2 for v in f[3].split(','))))
    elif f[0]=='T': T=[tuple(int(v)/2 for v in q.split(',')) for q in f[1].split(' ')]
