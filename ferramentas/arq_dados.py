"""Fichas de arquitetura: o que cada prédio tem de verdade, observado da rua (Street View), prédio por prédio.
m = centros (x,z no jogo) dos contornos que formam o prédio; ret = usa o retângulo (frente limpa).
ter = térreo da esquerda para a direita [peça, largura, cor]; pod = embasamento avançado; and = andares; lat = laterais; mur = muro na calçada."""
import math
from shapely.geometry import Point
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
W='f3f1ea'
FICHAS=[
 dict(n='660 prédio verde',m=[(-446,-456)],ret=1,cor='f1efe8',viga=['3f8a5c',1.1],
   ter=[['ripa',3,'e9e6dc'],['past',1,'f4f2ec'],['ripa',1.5,'d9d6cc'],['past',1.4,'f4f2ec'],['vao',4.6],['past',1.2,'f4f2ec'],['jan',1.6,23,'8d8d88'],['past',1.2,'f4f2ec']],
   **{'and':[dict(ate=2,t='terraco',cor='3f8a5c'),dict(t='corrida',j=17,peit='3f8a5c',b=8,ac=1)]},lat=dict(t='jan',j=16,b=3,fx='3f8a5c'),v660=1),
 dict(n='698 torre de faixas marrons',m=[(-492,-445),(-489,-446)],ret=1,cor='f0eee8',
   pod=dict(d=2.6,h=6.6,cor='b08a55',ter=[['madeira',3,'7a3a26'],['madeira',3,'7a3a26'],['liso',1],['vao',2.2],['porta',1,'6b2f22'],['jan',2,20]],past=1),
   ter=[['vao',1],['vao',1]],**{'and':[dict(t='corrida',j=17,peit='f4f2ee',b=5,fins=['8d7568',1.5,5],ac=1)]},lat=dict(t='jan',j=16,b=2)),
 dict(n='Liceu 740 casarão',m=[(-546,-452)],cor='eda55c',ret=1,emb='pedra',sobe=2.3,c740=1,l=2,ter=[['liso',1]],**{'and':[dict(t='liso')]},lat=dict(t='jan',j=18,cor='4a8799',b=5,w=.42),topo='beiral',molde='b3aba0'),
 dict(n='655 casa mostarda',m=[(-476,-395)],ret=1,cor='e3b653',ter=[['jan',1.4,'azul'],['jan',1.4,'azul'],['liso',.3],['ripa',1.2,'8a5a34']],
   **{'and':[dict(t='jan',j=20,cor='2f5b8c',b=3,w=.36,mold='2f5b8c')]},lat=dict(t='jan',j=20,b=2),topo='frontao',emb='d9aa48'),
 dict(n='643 casa branca e verde',m=[(-463,-409),(-464,-404)],ret=1,cor='f2f1ec',base2=['3f7350',1.7],
   ter=[['jan',1,20],['jan',1,20],['jan',1,20],['porta',.7,'1f5a3c'],['ripa',1.8,'1f5a3c']],**{'and':[dict(t='jan',j=16,b=4,w=.3)]},lat=dict(t='jan',j=16,b=2),viga=['a8583c',.35],topo='plat'),
 dict(n='625 predinho cinza',m=[(-437,-415),(-437,-408)],ret=1,cor='d5d9d2',ter=[['liso2',1,'5d6063'],['madeira',1.8,'6f7275'],['liso2',1.6,'5d6063']],viga=['a4552f',.35],
   **{'and':[dict(t='jan',j=18,cor='e8ebe6',b=2,w=.7,h=.36)]},lat=dict(t='jan',j=16,b=1),topo='plat'),
 dict(n='casa laranja',m=[(-444,-410)],ret=1,cor='e0803a',ter=[['jan',1,19],['jan',1,19],['jan',1,19]],**{'and':[dict(t='terraco',cor='e0803a')]},lat=dict(t='liso'),topo='frontao',base2=['f0ece2',1.6]),
 dict(n='prédio de toldos azuis',m=[(-425,-409),(-424,-410)],ret=1,cor='e4e3da',ter=[['jan',1,16],['porta',1,'2c4f86'],['jan',1,16]],**{'and':[dict(t='jan',j=16,b=3,w=.5,toldo='4f86b8',ac=1)]},lat=dict(t='jan',j=16,b=2),
   mur=dict(h=1.7,cor='ece9e0',seg=[['m',2],['gar',2,'2f5a9c'],['m',1]])),
 dict(n='602 casarão vermelho',m=[(-382,-455),(-383,-454)],ret=1,cor='b5482f',emb='b5482f',sobe=2.6,
   ter=[['jan',1,16,'pedra'],['jan',1,16,'pedra'],['jan',1,16,'pedra'],['jan',1,16,'pedra'],['madeira',2.2,'a9adb0']],**{'and':[dict(t='jan',j=16,b=5,w=.4)]},lat=dict(t='jan',j=16,b=2),topo='plat',viga=['8f3524',.4]),
 dict(n='574 esquina João Coqueiro',m=[(-403,-453)],cor='e0b48c',ter=[['liso',1],['porta',1,'6b4a30'],['liso',1]],**{'and':[dict(t='jan',j=16,b=0,w=.45)]},lat=dict(t='jan',j=16,b=0)),
 dict(n='541 torre do cobogó',m=[(-346,-471),(-345,-471)],ret=1,cor='eceae4',
   pod=dict(d=5,h=15,cor='dcdad2',ter=[['vao',1.4],['madeira',2,'5a4636'],['porta',1,'6b4a30'],['liso2',2.2,'c9a85a'],['vao',1.4]],faixas=1),
   ter=[['vao',1]],**{'and':[dict(t='varanda',b=8,pad=[0,0,1,0,0,1,0,0],par='7a5546',j=16,peit='eceae4')]},lat=dict(t='jan',j=16,b=3)),
 dict(n='505 casa salmão',m=[(-301,-477)],ret=1,cor='e0907a',emb='6a6b6c',sobe=2.4,ter=[['fran',1,'f3ede0'],['fran',1,'f3ede0'],['fran',1,'f3ede0'],['fran',1,'f3ede0']],**{'and':[]},lat=dict(t='jan',j=19,cor='f3ede0',b=2),topo='cornija',molde='9b9184'),
 dict(n='469 casa terracota',m=[(-276,-432),(-276,-430)],ret=1,cor='c77a62',ter=[['jan',1,18,'7a4a30'],['porta',1,'6b3f28'],['jan',1,18,'7a4a30']],**{'and':[dict(t='jan',j=18,cor='7a4a30',b=3,w=.5)]},lat=dict(t='jan',j=18,cor='7a4a30',b=2),topo='telha',mur=dict(h=2.9,cor='d07866',base='pedra')),
 dict(n='casa hortelã',m=[(-264,-439),(-264,-440)],ret=1,cor='eceee6',ter=[['jan',1,16],['porta',1,'2f6b4a'],['jan',1,16]],**{'and':[dict(t='jan',j=16,b=3,w=.4)]},lat=dict(t='jan',j=16,b=2),topo='telha',mur=dict(h=2.8,cor='cfe0cd',base='pedra',seg=[['m',3],['gar',1.4,'1f5a3c'],['m',.5]])),
 dict(n='421 predinho das portas cinza',m=[(-251,-438),(-250,-437)],ret=1,cor='eceae4',ter=[['ripa',2,'6f7a86'],['ripa',3,'6f7a86']],**{'and':[dict(ate=2,t='corrida',j=20,peit='eceae4',b=3,h=.5),dict(t='terraco',cor='eceae4',perg='5a6068')]},lat=dict(t='jan',j=16,b=2)),
 dict(n='prédio creme de quinas',m=[(-237,-435),(-236,-433)],ret=1,cor='e2d9c6',ter=[['vao',2],['past',.4,'e2d9c6'],['vao',2],['past',.4,'e2d9c6'],['vao',1.4]],**{'and':[dict(t='jan',j=16,b=5,w=.42,bico=1,ac=1)]},lat=dict(t='jan',j=16,b=3),mur=dict(h=.7,cor='e9e6dc',grade=2.8)),
 dict(n='406 colégio',m=[(-154,-439)],cor='efece2',emb='efece2',sobe=2.0,ter=[['jan',1,20]],bay=5.0,**{'and':[dict(ate=2,t='jan',j=18,cor='c9d0d2',b=0,w=.42),dict(t='arco',j=18,cor='c9d0d2',b=0,w=.42)]},lat=dict(t='jan',j=18,cor='c9d0d2',b=0,w=.42),topo='beiral',friso='f7f5ee'),
 dict(n='414 prédio creme',m=[(-199,-502)],ret=1,cor='e9e5da',ter=[['vao',2],['past',.4,'e9e5da'],['vao',2],['past',.4,'e9e5da'],['vao',2]],**{'and':[dict(t='jan',j=16,b=4,w=.62,ac=1)]},lat=dict(t='jan',j=16,b=3),mur=dict(h=3.0,cor='eadfc8',cap='telha',seg=[['m',3],['por',1,'8a4a2c'],['m',2]])),
 dict(n='casa do frontão',m=[(-167,-498)],ret=1,cor='eceae2',ter=[['fran',1,'8f9aa0'],['porta',1,'8f9aa0'],['fran',1,'8f9aa0']],**{'and':[dict(t='jan',j=25,b=2,w=.32)]},lat=dict(t='jan',j=25,b=2),topo='pediment',mur=dict(h=.9,cor='d8cdb6',grade=2.8)),
 dict(n='374 casa art déco',m=[(-139,-502)],ret=1,cor='d9cfb6',ter=[['jan',1,20],['porta',1,'5a4636'],['jan',1.2,20]],**{'and':[dict(t='jan',j=25,b=3,w=.55)]},lat=dict(t='jan',j=16,b=1),topo='curvo',mur=dict(h=1.6,cor='cfc4ab',grade=0)),
 dict(n='364 galpão grafitado',m=[(-119,-509)],ret=1,cor='6b6058',ter=[['madeira',3,'8a5f42'],['porta',1,'b98a4a']],**{'and':[]},lat=dict(t='liso'),topo='plat'),
 dict(n='300 palacete creme',m=[(-91,-402)],ret=1,cor='e6d9b2',ter=[['jan',1,18,'8a7a5c'],['porta',1,'6b5a3f'],['jan',1,18,'8a7a5c'],['jan',1,18,'8a7a5c']],**{'and':[dict(t='jan',j=25,b=4,w=.4,mold='cbbb90')]},lat=dict(t='jan',j=25,b=3),topo='cornija',mur=dict(h=1.3,cor='d6c79f',grade=2.4)),
 dict(n='261 torre de concreto',m=[(-92,-379),(-108,-366)],ret=1,cor='d3d0c8',pod=dict(d=5,h=11,cor='c4c1b8',ter=[['liso',1],['porta',.8,'4a4038'],['vao',1.2],['ripa',2,'3a3a3c'],['ripa',2,'3a3a3c']],ripas='34383c'),
   ter=[['vao',1]],**{'and':[dict(t='corrida',j=16,peit='d8d5cd',b=7,fins=['bdb9b0',.5,7],ac=1)]},lat=dict(t='jan',j=16,b=3)),
 dict(n='222 prédio de quadrícula',m=[(-69,-366),(-67,-367)],ret=1,cor='dddbd3',ter=[['vao',1],['vao',1],['vao',1]],**{'and':[dict(t='corrida',j=16,peit='e6e4dc',b=6,fins=['c2bfb6',.5,6],toldo2='dcdad0',ac=1)]},lat=dict(t='jan',j=16,b=3),jard=['8f8a80',1]),
 dict(n='219 prédio atrás das árvores',m=[(-68,-345),(-69,-345)],cor='d6d2c8',ret=1,ter=[['ripa',3,'2f3134'],['ripa',3,'2f3134'],['porta',1,'4a4a4c']],**{'and':[dict(t='jan',j=16,b=5,w=.6)]},lat=dict(t='jan',j=16,b=3)),
 dict(n='197 prédio cinza',m=[(-66,-327),(-67,-327),(-68,-327)],ret=1,cor='c9c7c0',ter=[['vao',1],['ripa',2,'5a5c5e'],['vao',1]],**{'and':[dict(t='jan',j=16,b=5,w=.5)]},lat=dict(t='jan',j=16,b=3),mur=dict(h=2.4,cor='d8d5cc',seg=[['m',3],['por',.8,'e4e2da'],['m',2]])),
 dict(n='172 prédio amarelo',m=[(15,-303)],ret=1,cor='e2a63c',ter=[['jan',1,18,'6b4630'],['porta',1,'5a3a26'],['jan',1,18,'6b4630']],**{'and':[dict(t='varanda',b=4,pad=[1,1,1,1],par='f6f3ea',rasa=1,j=18,cor='6b4630')]},lat=dict(t='jan',j=18,cor='6b4630',b=3),mur=dict(h=.8,cor='cfc6b2',grade=2.6)),
 dict(n='140 prédio creme',m=[(22,-291)],ret=1,cor='ddcda6',ter=[['jan',1.6,16],['jan',1,16]],**{'and':[dict(t='jan',j=16,b=2,w=.7,ac=1)]},lat=dict(t='jan',j=16,b=4),topo='telha',mur=dict(h=2.9,cor='eee2bd',cap='telha',seg=[['m',3],['por',.7,'7a3a22'],['gar',1.6,'7a3a22'],['m',2]])),
 dict(n='161 prédio de varandas',m=[(1,-338)],ret=1,cor='d8d3ca',ter=[['ripa',2,'4a4038'],['ripa',2,'4a4038'],['ripa',1,'4a4038']],**{'and':[dict(t='varanda',b=2,pad=[1,1],par='e4e0d6',j=16,peit='b08a6a')]},lat=dict(t='jan',j=16,b=3)),
 dict(n='prédio branco de grade',m=[(7,-325),(12,-316)],ret=1,cor='eceae4',ter=[['jan',1,20],['porta',1,'4a4038'],['jan',1,20]],**{'and':[dict(t='jan',j=16,b=4,w=.45)]},lat=dict(t='jan',j=16,b=3),mur=dict(h=.6,cor='b5654a',grade=2.8)),
 dict(n='112 prédio cinza e rosa',m=[(35,-274)],ret=1,cor='d9d9d6',ter=[['vao',1],['vao',1],['vao',1]],**{'and':[dict(t='corrida',j=17,peit='e4e4e0',b=6,alt='d96a78',fins=['b9bab8',.4,6],ac=1)]},lat=dict(t='jan',j=16,b=3),mur=dict(h=.5,cor='e4e2dc',grade=2.8,gc='f0f0ee')),
 dict(n='86 prédio das jardineiras',m=[(42,-251),(46,-253)],ret=1,cor='ddd2bd',ter=[['ripa',4,'a89878'],['porta',1,'5a4636']],**{'and':[dict(ate=2,t='terraco',cor='cfc4ad'),dict(t='varanda',b=3,pad=[1,0,1],par='e6decb',j=16,peit='ddd2bd')]},lat=dict(t='jan',j=16,b=3)),
 dict(n='61 prédio das varandas marrons',m=[(65,-211)],ret=1,cor='ded6c8',ter=[['vao',1],['vao',1],['vao',1]],**{'and':[dict(t='varanda',b=3,pad=[0,0,1],par='6b4c40',j=16,peit='ded6c8',ac=1)]},lat=dict(t='jan',j=16,b=3),mur=dict(h=.8,cor='b7a88f',grade=2.6,gc='1f5a3c')),
 dict(n='torre branca de varandas',m=[(-12,-219)],ret=1,cor='eeece6',ter=[['vao',1],['liso2',1,'b99a62'],['vao',1]],**{'and':[dict(t='varanda',b=6,pad=[0,1,0,0,1,0],par='e2e0da',j=16,peit='eeece6')]},lat=dict(t='jan',j=16,b=4)),
 dict(n='casa azul-petróleo',m=[(-374,-412)],ret=1,cor='5aa7a0',ter=[['jan',1,16],['jan',1,16]],**{'and':[]},lat=dict(t='liso'),topo='telha',mur=dict(h=3.0,cor='f2f1ec',base='5f8f95',seg=[['m',2],['por',.6,'7a4a2c'],['m',1],['gar',1.6,'7a4a2c'],['m',.5]])),
 dict(n='casa creme de telhas',m=[(-332,-427)],ret=1,cor='e9dfc6',ter=[['jan',1,16],['porta',1,'6b4a30'],['jan',1,16]],**{'and':[dict(t='jan',j=16,b=3,w=.45)]},lat=dict(t='jan',j=16,b=2),topo='telha',mur=dict(h=2.6,cor='d3cdc0',cap='telha')),
 dict(n='casa do muro hortelã',m=[(-360,-421)],ret=1,cor='e8dcc0',ter=[['jan',1,18,'6b4a30'],['porta',1,'6b4a30'],['jan',1,18,'6b4a30']],**{'and':[dict(t='jan',j=18,cor='6b4a30',b=3,w=.45)]},lat=dict(t='jan',j=18,cor='6b4a30',b=2),topo='telha',mur=dict(h=2.6,cor='bcd8cc')),
 dict(n='casa do portão verde',m=[(-318,-424)],ret=1,cor='d9cdb0',ter=[['jan',1,16],['jan',1,16]],**{'and':[dict(t='jan',j=16,b=3,w=.4)]},lat=dict(t='jan',j=16,b=2),topo='telha',mur=dict(h=2.4,cor='e4e2da',seg=[['gar',2,'3f9a3c'],['m',2]])),
]
# ---- Rua General Glicério, a partir das fotos de março de 2026 ----
GG='Rua General Glicério'; J_=lambda **k:k
FICHAS+=[
 dict(n='GG 226 lojas da praça',rua=GG,m=[(-670,817),(-670,813)],ret=1,cor='f0f0ee',ter=[['loja',2,'e3cf6a','e3cf6a'],['loja',2.2,'2a57a5'],['vao',1.2],['vao',1.6]],**{'and':[J_(t='corrida',j=16,peit='f4f4f2',b=6,h=.52,fins=['f4f4f2',.35,6])]},lat=J_(t='jan',j=16,b=3,w=.6)),
 dict(n='GG 267 casa das portas azuis',rua=GG,m=[(-612,804)],ret=1,cor='f2f1ed',ter=[['liso',.5],['madeira',1.3,'2f7fb8'],['liso',.5],['madeira',1.3,'2f7fb8'],['liso',.5]],base2=['a79f92',1.2],viga=['f2f1ed',.8],**{'and':[J_(ate=2,t='jan',j=18,cor='3f86b8',b=2,w=.3),J_(t='jan',j=16,b=4,w=.72,ac=1)]},lat=J_(t='jan',j=18,cor='3f86b8',b=3,w=.4),topo='beiral'),
 dict(n='GG torre da esquina',rua='Rua General Cristóvão Barcelos',m=[(-612,826)],ret=1,cor='e9e3d0',ter=[['vao',1,'7d8184'],['vao',1,'7d8184'],['vao',1,'7d8184']],**{'and':[J_(t='corrida',j=16,peit='e9e3d0',b=6,ac=1)]},lat=J_(t='corrida',j=16,peit='e9e3d0',b=5,ac=1),mur=J_(h=.35,cor='8d8a80',grade=1.7,gc='2f7f72')),
 dict(n='GG prédio de vidro',rua='Rua General Cristóvão Barcelos',m=[(-592,831),(-591,829)],ret=1,cor='e6e3dc',ter=[['liso',.4],['vidro',3],['liso',.3]],viga=['d5d3cb',.5],**{'and':[J_(ate=2,t='corrida',j=17,peit='8fbfb2',b=4),J_(t='varanda',b=2,pad=[1,1],par='a9d3c8',j=17)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='GG 187 prédio de venezianas',rua='Rua Professora Estelita Lins',m=[(-619,762)],ret=1,cor='f1efe9',emb='pedra',sobe=1.3,ter=[['jan',1,18,'f4f3ee'],['jan',1,18,'f4f3ee'],['jan',1,18,'f4f3ee'],['jan',1,18,'f4f3ee']],**{'and':[J_(t='jan',j=18,cor='f4f3ee',b=5,w=.4,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=3,w=.45),topo='beiral',mur=J_(h=.35,cor='b9b3a6',grade=1.5)),
 dict(n='GG 175 varandas com toldos',rua=GG,m=[(-615,741),(-613,738)],ret=1,cor='e6e2d8',ter=[['liso2',1.6,'c2a183'],['vao',.9,'f1efe8'],['ripa',1,'4a3f3a'],['ripa',1.8,'4a3f3a']],viga=['c2a183',1.2],**{'and':[J_(t='varanda',b=2,pad=[1,1],par='8d99a3',j=16,toldo='e0c48c')]},lat=J_(t='jan',j=16,b=3),jard=['8f8a7c',1]),
 dict(n='GG prédio creme de grade',rua=GG,m=[(-612,724)],ret=1,cor='ddd3bb',ter=[['vao',1],['vao',1],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='ece5d2',b=5,fins=['ddd3bb',.4,5],ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.3,cor='c9c2b0',grade=2.6,gc='3a3c3f')),
 dict(n='GG 149 prédio laranja das janelas redondas',rua=GG,m=[(-612,707),(-614,707)],ret=1,cor='d8725a',ter=[['jan',1,18,'f4f3ee'],['liso',.7],['porta',1.3,'2b3a33'],['liso',.7],['jan',1,18,'f4f3ee']],**{'and':[J_(t='cols',cols=['v','v','o','j','j','o','v','v'])]},lat=J_(t='jan',j=18,cor='f4f3ee',b=3,w=.4),topo='beiral',mur=J_(h=1.3,cor='d07a60',grade=2.9,gc='2f6b45',base='pedra',seg=[['m',3],['por',.7,'2f6b45'],['m',3]])),
 dict(n='GG 176 prédio branco estreito',rua=GG,m=[(-672,739)],ret=1,cor='f0eee7',ter=[['madeira',1.5,'b99c7c'],['madeira',1.5,'b99c7c'],['vao',1.6]],**{'and':[J_(t='jan',j=16,b=3,w=.62,ac=1,mold='fbfaf5')]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.2,cor='b9b09c',grade=2.6,gc='8a7350',seg=[['gar',2,'8a7350'],['m',.2],['gar',2,'8a7350'],['m',.2],['por',.8,'8a7350']])),
 dict(n='GG prédio lilás de pilotis',rua=GG,m=[(-672,723)],ret=1,cor='ddd2dc',ter=[['vao',1,'8fb3a6'],['vao',1,'8fb3a6'],['vao',1,'8fb3a6'],['vao',1,'8fb3a6']],viga=['e6dfe6',.7],**{'and':[J_(t='jan',j=16,b=5,w=.6,ac=1,fx='cdbfcc')]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.5,cor='6f6b66',grade=2.7,gc='2b2c30')),
 dict(n='GG prédio creme de varandinhas',rua=GG,m=[(-678,705),(-677,705)],ret=1,cor='ebe5d4',ter=[['vao',1.6],['porta',1,'5a3a28'],['vao',.9]],**{'and':[J_(t='varanda',b=3,pad=[0,1,0],par='f2ecdc',j=19,cor='f4f3ee')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='GG 132 prédio de concreto',rua=GG,m=[(-672,681),(-664,681),(-664,682)],ret=1,cor='cfcdc2',ter=[['vao',1],['liso2',1.6,'74402f'],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='d6d4c9',b=4,fins=['bebcb0',.45,4],ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.2,cor='b9b09c',grade=1.9,gc='c2ad7c')),
 dict(n='GG 131 casa da varanda',rua=GG,m=[(-607,689)],ret=1,cor='ece3cb',ter=[['fran',1,'8b98a6'],['fran',1,'8b98a6'],['fran',1,'8b98a6']],**{'and':[J_(ate=2,t='terraco',cor='f2ecdc'),J_(t='jan',j=18,cor='8b98a6',b=3,w=.4)]},lat=J_(t='jan',j=18,cor='8b98a6',b=2),topo='telha',mur=J_(h=2.5,cor='f2efe6',base='pedra',seg=[['m',3],['por',.6,'5a4030'],['m',2]])),
 dict(n='GG 107 torre de faixas',rua=GG,m=[(-612,661)],ret=1,cor='f0ece3',ter=[['ripa',1.4,'c4c8ca'],['liso2',1.9,'c2a78e'],['ripa',1.3,'e9e9e6'],['liso',.5]],viga=['cf7a52',1.5],**{'and':[J_(ate=2,t='terraco',cor='f3efe6'),J_(t='corrida',j=16,peit='c98a68',b=4,ac=1,fins=['f0ece3',.5,4])]},lat=J_(t='jan',j=16,b=2)),
 dict(n='GG 98 prédio das portas de madeira',rua=GG,m=[(-611,649)],ret=1,cor='f1eee5',ter=[['madeira',1.2,'5e3626'],['madeira',1.5,'5e3626'],['ripa',1.1,'3f8052'],['past',.4,'b98f7c']],**{'and':[J_(t='jan',j=16,b=3,w=.66,ac=1,toldo='b9bcbc')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='GG 84 prédio dos arcos',rua=GG,m=[(-606,636),(-613,636)],ret=1,cor='f2eee3',ter=[['arco',1],['arco',1],['arco',1]],**{'and':[J_(t='jan',j=16,b=4,w=.6,ac=1,bico=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.25,cor='d5cdbb',grade=2.4,gc='5e4632')),
 dict(n='GG 58 prédio cinza de faixas',rua=GG,m=[(-606,619),(-604,619)],ret=1,cor='c3c8ca',ter=[['vao',1],['vao',1],['vao',1],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='cfd3d3',b=6,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.3,cor='a9a69c',grade=2.6,gc='2b2c30')),
 dict(n='GG 55 prédio de brises',rua=GG,m=[(-606,598),(-611,598)],ret=1,cor='e6e9ec',ter=[['vao',1],['liso2',1,'4f5a4a'],['vao',1.4]],**{'and':[J_(t='corrida',j=17,peit='eef0f2',b=6,h=.6,fins=['d9dee2',.16,16])]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.2,cor='b9bcbc',grade=2.2,gc='cfd4d6')),
 dict(n='GG 64 prédio da porta de madeira',rua=GG,m=[(-671,622)],ret=1,cor='efeee9',ter=[['vao',1.2],['vao',.9],['madeira',1.1,'7a4326'],['liso',.4]],**{'and':[J_(t='corrida',j=16,peit='f3f2ed',b=3,ac=1,fins=['f3f2ed',.5,3])]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.7,h=.2,cor='cfcabd',grade=1.7,gc='4a3f36')),
 dict(n='GG prédio do ripado dourado',rua=GG,m=[(-671,605)],ret=1,cor='ebe9e1',ter=[['ripa',1.4,'b8934f'],['vao',1.3],['vao',1.3]],**{'and':[J_(t='jan',j=16,b=5,w=.68,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='GG prédio do painel de madeira',rua=GG,m=[(-671,641),(-672,641)],ret=1,cor='e4e0d3',ter=[['vao',1],['madeira',1.4,'c98a4a'],['vao',1]],**{'and':[J_(t='jan',j=16,b=4,w=.62,ac=1,toldo='eceae2')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='GG escola colorida',rua=GG,m=[(-673,759)],ret=1,cor='c1564a',emb='f0ede6',sobe=1.4,ter=[['jan',1,20],['porta',.9,'2f5fb5'],['porta',.9,'2f5fb5'],['jan',1,20]],viga=['f4f2ec',.7],**{'and':[J_(t='corrida',j=16,peit='c1564a',b=4,h=.5,fins=['f4f2ec',.45,4])]},lat=J_(t='jan',j=16,b=3,fx='f4f2ec'),topo='beiral',mur=J_(h=2.3,cor='cdb9a0',seg=[['m',2.4],['por',1.6,'2f5fb5'],['m',2.4]])),
]
# ---- Praça São Salvador, fotos de maio de 2026 ----
SS='Praça São Salvador'; RS='Rua São Salvador'; EJ='Rua Esteves Júnior'
FICHAS+=[
 dict(n='SS bombeiros',l=2,al=66,rua=SS,m=[(762,-81),(749,-86)],ret=1,cor='bb4a50',ter=[['garagem',1],['garagem',1]],**{'and':[J_(t='jan',j=16,b=3,w=.34,mold='f4f1ea')]},lat=J_(t='jan',j=16,b=2,w=.4),topo='plat'),
 dict(n='SS torre dos bombeiros',l=4,al=118,rua=SS,m=[(770,-70),(764,-77)],ret=1,cor='bb4a50',base2=['f1eee6',.5],ter=[['jan',1,20],['jan',1,20]],**{'and':[J_(ate=2,t='jan',j=16,b=3,w=.5,mold='f4f1ea'),J_(ate=3,t='cols',cols=['.','o','.']),J_(t='jan',j=20,b=3,w=.5,mold='f4f1ea')]},lat=J_(t='jan',j=16,b=2,w=.4),topo='plat'),
 dict(n='SS 59 prédio bege',rua=RS,m=[(734,-8),(732,-11)],ret=1,cor='ece8dc',ter=[['vao',1.4],['liso2',1.6,'d8cfa8'],['porta',.8,'4a4038'],['ripa',1.2,'e9e6da']],**{'and':[J_(t='jan',j=16,b=4,w=.62,h=.46,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.8,h=.2,cor='cfc6b4',grade=2.5,gc='6f5638')),
 dict(n='SS casa de pastilhas azuis',rua=RS,m=[(724,3)],ret=1,cor='c0d0dc',ter=[['jan',1,20],['jan',1,20]],**{'and':[J_(t='jan',j=16,b=2,w=.55,bico=1)]},lat=J_(t='jan',j=16,b=1),mur=J_(o=1.8,h=.7,cor='c0d0dc',grade=2.6,gc='2b2c30')),
 dict(n='SS 71 prédio creme de quinas',rua=RS,m=[(715,8),(709,2)],ret=1,cor='f3ecda',ter=[['jan',1,20],['porta',.8,'3a3a3c'],['jan',1,20]],base2=['d9b8a6',4.6],**{'and':[J_(t='jan',j=16,b=3,w=.72,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.8,h=.3,cor='d9b8a6',grade=2.5,gc='2b2c30')),
 dict(n='SS bar da esquina',rua=RS,m=[(705,14),(703,16),(702,15)],ret=1,cor='e6edd8',ter=[['loja',1,'a8322c','c0392b'],['loja',1,'a8322c','c0392b']],**{'and':[J_(t='jan',j=16,b=3,w=.74,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=3,w=.5)),
 dict(n='SS prédio bege e rosado',rua=RS,m=[(678,24),(678,22),(679,27)],ret=1,cor='e8dccb',ter=[['loja',1.3,'f2c230','f2c230'],['loja',1,'c0453c']],**{'and':[J_(t='corrida',j=16,peit='e8dccb',b=5,alt='d8696a',ac=1,fins=['e8dccb',.4,5])]},lat=J_(t='jan',j=16,b=3)),
 dict(n='SS prédio de painéis verdes',rua=RS,m=[(665,28)],ret=1,cor='f0f0ea',ter=[['vao',1],['porta',.7,'4a4a4c'],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='f0f0ea',b=4,alt='7fae9a',ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.6,h=1,cor='5b8a4c',grade=2.3,gc='2b2c30')),
 dict(n='SS 5 casa dos arcos',l=3,al=92,rua=SS,m=[(630,-7),(631,-8),(632,-8)],ret=1,cor='d9c5b8',ter=[['arco',1.2],['arco',1.4],['jan',.6,18,'7d8f84']],**{'and':[J_(t='jan',j=18,cor='7d8f84',b=3,w=.42)]},lat=J_(t='jan',j=18,cor='7d8f84',b=2),topo='telha',mur=J_(h=.6,cor='b9b1a2',grade=2.9,gc='2b2c30')),
 dict(n='SS casa azul das molduras de pedra',l=2,al=70,rua=SS,m=[(626,-17)],ret=1,cor='b7d2e8',emb='c9c6bc',sobe=.7,ter=[['jan',1,20,'pedra'],['jan',1,20,'pedra'],['jan',1,20,'pedra']],viga=['f1f3f2',.35],**{'and':[J_(t='jan',j=16,b=3,w=.34,h=.62,mold='a39a8c')]},lat=J_(t='jan',j=16,b=2),topo='telha'),
 dict(n='SS casa amarela',l=2,al=74,rua=SS,m=[(640,0)],ret=1,cor='ecdc96',ter=[['jan',1,18,'5b7a68'],['porta',1,'5b7a68'],['jan',1,18,'5b7a68']],**{'and':[J_(t='jan',j=19,cor='5b7a68',b=3,w=.34,h=.66,mold='f7f2e0')]},lat=J_(t='jan',j=18,cor='5b7a68',b=2),topo='cornija'),
 dict(n='SS 36 mercado',rua=EJ,m=[(663,-86),(668,-83)],ret=1,cor='e4e4e0',ter=[['loja',1,'2b2526'],['loja',1.2,'2b2526'],['loja',1,'2b2526']],viga=['cfcfca',.5],**{'and':[J_(t='jan',j=16,b=5,w=.72,ac=1)]},lat=J_(t='jan',j=16,b=5,w=.5)),
 dict(n='SS prédio das faixas azuis',rua=EJ,m=[(676,-85),(674,-88),(682,-94),(685,-87)],ret=1,cor='f3f2ee',ter=[['ripa',1,'4a4542'],['vao',1.2],['ripa',1,'4a4542']],viga=['2f57b5',.9],**{'and':[J_(t='corrida',j=16,peit='2f57b5',b=4,ac=1,fins=['f3f2ee',.4,4])]},lat=J_(t='jan',j=16,b=3)),
 dict(n='SS 30 predinho cinza-claro',rua=EJ,m=[(693,-99),(694,-95)],ret=1,cor='e0ddd4',ter=[['jan',1.1,16],['jan',1,16],['porta',.9,'4a3f38']],**{'and':[J_(t='jan',j=16,b=3,w=.66,bico=1)]},lat=J_(t='jan',j=16,b=2)),
 dict(n='SS sobrado amarelo',l=2,al=66,rua=EJ,m=[(701,-104)],ret=1,cor='f3d592',ter=[['vao',1.6,'f7efd6'],['porta',.7,'8f8a80']],viga=['f7efd6',.5],**{'and':[J_(t='jan',j=18,cor='b9b6ac',b=2,w=.36,mold='f7efd6')]},lat=J_(t='liso'),topo='pediment'),
 dict(n='SS sobrado verde',rua=EJ,m=[(707,-106)],ret=1,cor='a5d6b8',ter=[['jan',1,16,'pedra'],['porta',.9,'f1efe8'],['jan',1,16,'pedra']],viga=['f1f3ee',.4],**{'and':[J_(t='jan',j=16,b=3,w=.4,h=.58,mold='f4f3ee')]},lat=J_(t='jan',j=16,b=2),topo='cornija'),
 dict(n='SS prédio dos cobogós',rua=EJ,m=[(717,-109),(718,-108)],ret=1,cor='ebe7dc',ter=[['vao',1],['vao',1]],**{'and':[J_(t='cobogo',cor='b9a78c',viga='d9d3c4',j=16)]},lat=J_(t='jan',j=16,b=3),mur=J_(o=1.6,h=.3,cor='a9a294',grade=2.6,gc='2b2c30')),
 dict(n='SS 24 prédio das portas de madeira',rua=EJ,m=[(739,-118),(738,-117),(738,-118)],ret=1,cor='ece7db',ter=[['madeira',1,'7d4029'],['past',.25,'7a6658'],['madeira',.8,'7d4029'],['past',.25,'7a6658'],['madeira',.8,'7d4029'],['past',.25,'7a6658'],['madeira',.8,'7d4029']],**{'and':[J_(t='jan',j=16,b=4,w=.74,ac=1,toldo='eceae4')]},lat=J_(t='jan',j=16,b=3)),
]
# ---- Largo do Machado, fotos de 2016 a 2026 ----
LM='Largo do Machado'
FICHAS+=[
 dict(n='LM 21 centro comercial',rua=LM,m=[(876,-361),(878,-360)],ret=1,cor='eadcbc',ter=[['loja',1,'23252b'],['vidro',1.2],['loja',1,'5a2348'],['loja',1,'d0322c'],['loja',.8,'2f5fb5']],viga=['efe3c8',1.2],**{'and':[J_(ate=2,t='corrida',j=17,peit='4a3a44',b=6),J_(t='corrida',j=16,peit='eadcbc',b=10,ac=1,fins=['efe3c8',.4,8])]},lat=J_(t='jan',j=16,b=5,w=.6)),
 dict(n='LM prédio creme antigo',rua=LM,m=[(914,-372)],ret=1,cor='ebe2cd',ter=[['past',.3,'d6c9ae'],['arco',1.3],['past',.3,'d6c9ae'],['loja',1.2,'3a6aa8'],['past',.3,'d6c9ae'],['arco',1.3],['past',.3,'d6c9ae']],viga=['f4eedf',.8],**{'and':[J_(ate=3,t='varanda',b=5,pad=[1,0,1,0,1],par='ded2b8',j=18,cor='c9c4b4',rasa=1),J_(t='jan',j=18,cor='c9c4b4',b=6,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=5,w=.5),topo='cornija'),
 dict(n='LM prédio vermelho e branco',rua=LM,m=[(938,-383)],ret=1,cor='efe9dc',ter=[['loja',1,'2f5fa8'],['loja',1,'8a7a52'],['loja',1,'c0392b']],**{'and':[J_(t='corrida',j=16,peit='c25a42',b=5,ac=1,fins=['c25a42',.5,5])]},lat=J_(t='jan',j=16,b=5,w=.5,ac=1)),
 dict(n='LM loja baixa vermelha',rua=LM,m=[(962,-389)],ret=1,l=1,cor='d2333a',ter=[['loja',1,'e0444a'],['loja',1.2,'e0444a'],['loja',1,'e0444a']],**{'and':[]},lat=J_(t='liso')),
 dict(n='LM 20 prédio creme',rua=LM,m=[(832,-502),(832,-503)],ret=1,cor='efe7d6',ter=[['loja',1,'8a5a34'],['loja',1,'3f6fb5'],['madeira',1,'3a5a78'],['loja',1,'3f8f6f']],**{'and':[J_(t='jan',j=16,b=6,w=.62,ac=1,bico=1)]},lat=J_(t='jan',j=16,b=4,w=.55,ac=1)),
 dict(n='LM prédio das linhas de barro',rua=LM,m=[(850,-508),(852,-505)],ret=1,cor='efe4d0',ter=[['loja',1,'2f6f62','2f7f72'],['loja',1.3,'2f6f62','2f7f72']],**{'and':[J_(t='jan',j=18,cor='b9b6ae',b=5,w=.72,ac=1,fx='c9875a')]},lat=J_(t='jan',j=16,b=4,w=.6,fx='c9875a')),
 dict(n='LM prédio da esquina verde-oliva',rua='Rua Bento Lisboa',m=[(792,-489),(793,-485)],ret=1,cor='d3c8b0',ter=[['loja',1,'b5342e'],['past',.2,'6f7a4a'],['loja',1,'3f6b3a'],['past',.2,'6f7a4a'],['loja',1,'b5342e'],['past',.2,'6f7a4a'],['loja',1,'2b2826']],viga=['7b8656',.7],**{'and':[J_(t='corrida',j=16,peit='d3c8b0',b=8,ac=1,fins=['7b8656',.35,8])]},lat=J_(t='corrida',j=16,peit='d3c8b0',b=4,ac=1)),
 dict(n='LM torre de vidro do Catete',rua='Rua do Catete',m=[(1042,-440),(1039,-441),(1040,-441)],ret=1,cor='c4c0b4',ter=[['loja',1,'c0392b'],['loja',1,'e0a33e'],['vidro',1.4],['loja',1,'2f5fb5'],['loja',1,'3f8f6f']],viga=['8f8b80',1.4],**{'and':[J_(t='corrida',j=17,peit='cfcabd',b=9,h=.56,ac=1)]},lat=J_(t='corrida',j=17,peit='cfcabd',b=4)),
]
# ---- pracinha da Rua Alice (Praça Maria Portugal), fotos de 2019 e 2026 ----
AL='Rua Sebastião de Lacerda'
FICHAS+=[
 dict(n='AL prédio creme das lojas',rua='Rua das Laranjeiras',m=[(-401,248),(-402,247)],ret=1,cor='efe6d0',ter=[['loja',1,'2f7a4a','2f7a4a'],['loja',1,'c0392b'],['porta',.7,'4a4038'],['loja',1,'e9e4d6']],**{'and':[J_(t='jan',j=16,b=6,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4,w=.5,ac=1)),
 dict(n='DD 132 prédio rosa das varandas (casa da vó)',rua='Rua Dois de Dezembro',m=[(868.9,-661.5),(867.2,-656.9)],ret=1,cor='ecc6cd',ter=[['jan',1,16,'e9e6df'],['jan',1,16,'e9e6df'],['porta',.9,'4a3f3c'],['jan',1,16,'e9e6df'],['jan',1,16,'e9e6df']],**{'and':[J_(t='varanda',b=4,pad=[0,1,1,1],par='e3b3c0',j=16,peit='f1ece4')]},lat=J_(t='jan',j=16,b=4,w=.5,ac=1),mur=J_(h=.5,cor='d6d3cc',grade=2.9)),
 dict(n='AL prédio bege atrás do muro',rua=AL,m=[(-408,272)],cor='e9dfc6',ter=[['liso',1]],**{'and':[J_(t='jan',j=16,b=5,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=4,w=.5,ac=1)),
 dict(n='AL prédio bege da esquina',rua=AL,m=[(-392,292),(-393,293)],ret=1,cor='efe8d8',ter=[['garagem',1],['porta',.8,'5a4632'],['liso',1]],**{'and':[J_(t='jan',j=16,b=5,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4,w=.5,ac=1)),
 dict(n='AL farmácia da esquina',rua=AL,m=[(-451,317)],ret=1,cor='efe6d2',ter=[['madeira',.7,'2f55a4'],['loja',1.6,'f4f2ee','c8322c']],**{'and':[J_(t='jan',j=20,b=4,w=.5,ac=1)]},lat=J_(t='jan',j=20,b=3,w=.5),topo='telha'),
 dict(n='AL sobrado creme de sacadas',rua=AL,l=2,m=[(-435,321),(-434,321)],ret=1,cor='ece4d0',ter=[['jan',1,20],['porta',.7,'5a4632'],['jan',1,20]],**{'and':[J_(t='jan',j=19,cor='e9e4d6',b=3,w=.5,h=.7)]},lat=J_(t='jan',j=16,b=2,w=.4),topo='cornija',mur=J_(o=1.8,h=1.7,cor='8f8a80')),
 dict(n='AL sobrado branco de venezianas',rua=AL,l=2,m=[(-417,324)],ret=1,cor='f4f2ec',ter=[['jan',1,18,'dfe3e0'],['jan',1,18,'dfe3e0']],**{'and':[J_(t='jan',j=19,cor='dfe3e0',b=2,w=.5,h=.7)]},lat=J_(t='jan',j=18,cor='dfe3e0',b=2,w=.4),topo='cornija',mur=J_(o=2,h=1.1,cor='f1efe8',grade=1.7,gc='2b2c30')),
]
# ---- Parque Guinle: os três prédios de Lúcio Costa, fotos de 2024 ----
PG='Rua Paulo Cezar de Andrade'
FICHAS+=[
 dict(n='PG edifício Bristol',rua=PG,m=[(470,-426),(471,-426)],ret=1,cor='f3f0e8',ter=[['vao',1,'f3f0e8']]*6,**{'and':[J_(t='costa',b=12,pad=[0,0,1,1,1,0,1,1,1,0,1,1],cor='a85a44',br='a9c3dc')]},lat=J_(t='liso'),mur=J_(o=2.2,h=.5,cor='b9b2a2',grade=3,gc='2f6b45')),
 dict(n='PG edifício Caledônia',rua=PG,m=[(436,-510),(436,-511)],ret=1,cor='f3f0e8',ter=[['vao',1,'f3f0e8']]*6,**{'and':[J_(t='costa',b=12,pad=[1,1,0,1,1,1,0,0,1,1,0,1],cor='a85a44',br='d8b9b2')]},lat=J_(t='liso'),mur=J_(o=2.2,h=.5,cor='b9b2a2',grade=3,gc='2f6b45')),
 dict(n='PG edifício Nova Cintra',rua='Rua Gago Coutinho',m=[(486,-366),(486,-367)],ret=1,cor='f3f0e8',ter=[['vao',1,'f3f0e8'],['vidro',1],['vao',1,'f3f0e8'],['vao',1,'f3f0e8']],**{'and':[J_(t='corrida',j=16,peit='2f6fb0',b=9,ac=1)]},lat=J_(t='costa',b=4,pad=[1,0,1,1],cor='a85a44',br='a9c3dc'),mur=J_(o=2,h=.5,cor='b9b2a2',grade=3,gc='2b2c30')),
]
# ---- Cosme Velho, em volta da estação, fotos de 2024 e 2026 ----
CV='Rua Cosme Velho'
FICHAS+=[
 dict(n='CV palacete amarelo da esquina',rua=CV,m=[(-1498,782)],ret=1,cor='e4c064',viga=['8a6238',.4],ter=[['arco',1],['porta',.7,'6a4a2a'],['arco',1]],**{'and':[J_(t='arco',j=25,cor='f4eedd',b=3,w=.42,mold='8a6238')]},lat=J_(t='arco',j=25,cor='f4eedd',b=3,w=.4,mold='8a6238'),topo='cornija',mur=J_(o=1.6,h=2.4,cor='b9b2a2',grade=1.7,gc='f1efe8')),
 dict(n='CV casa amarela ao lado',rua='Rua Smith de Vasconcelos',m=[(-1481,787)],ret=1,cor='e9cf7c',ter=[['jan',1,18,'6a4a2a'],['porta',.7,'6a4a2a'],['jan',1,18,'6a4a2a']],**{'and':[J_(t='jan',j=18,cor='6a4a2a',b=3,w=.42,mold='f4eedd')]},lat=J_(t='jan',j=18,cor='6a4a2a',b=2,w=.4),topo='telha',mur=J_(o=1.4,h=2.4,cor='b9b2a2',grade=1.5,gc='f1efe8')),
 dict(n='CV prédio branco de varandas',rua=CV,m=[(-1372,836),(-1375,835)],ret=1,cor='f1eee6',ter=[['loja',1,'d0322c','e0a33e'],['vidro',1],['loja',1,'2f5fb5']],**{'and':[J_(t='varanda',b=4,pad=[1,0,0,1],par='e4e0d6',j=16,cor='c9c4b4')]},lat=J_(t='jan',j=16,b=4,w=.5,ac=1)),
]
# ---- Largo do Boticário e o beco, fotos de 2012 e 2026 ----
LB='Largo do Boticário'; BB='Beco do Boticário'
FICHAS+=[
 dict(n='LB casa branca de azul',rua=LB,m=[(-1822.8,638)],ret=1,l=2,al=80,cor='f4f2ec',ter=[['garagem',.8,'2b2c30'],['porta',.6,'2f5fa8'],['jan',1,18,'2f5fa8']],**{'and':[J_(t='jan',j=19,cor='dfe6f0',b=3,w=.46,h=.7,mold='2f5fa8')]},lat=J_(t='jan',j=18,cor='2f5fa8',b=2,w=.4),topo='curvo'),
 dict(n='LB casa verde-água',rua=LB,m=[(-1813,640),(-1804,644),(-1804,646)],ret=1,l=2,al=80,cor='9fd8c0',viga=['e6efe6',.5],ter=[['jan',1,20],['arco',1.2],['jan',1,20]],**{'and':[J_(t='jan',j=19,cor='eef3ee',b=3,w=.46,h=.72,mold='e6efe6')]},lat=J_(t='jan',j=18,cor='e6efe6',b=2,w=.4),topo='curvo'),
 dict(n='LB sobrado amarelo de azul',rua=LB,m=[(-1796,638)],ret=1,l=3,al=125,cor='f0d264',viga=['f7ecc0',.5],ter=[['jan',1,18,'2f5fa8'],['porta',.7,'2f5fa8'],['jan',1,18,'2f5fa8']],**{'and':[J_(ate=1,t='jan',j=18,cor='2f5fa8',b=2,w=.6,h=.66,mold='8fa8c8'),J_(t='jan',j=19,cor='dfe6f0',b=2,w=.44,h=.6,mold='2f5fa8')]},lat=J_(t='jan',j=18,cor='2f5fa8',b=2,w=.4),topo='curvo'),
 dict(n='LB casa branca dos arcos',rua=LB,m=[(-1777.2,626.1),(-1777.4,625.1)],ret=1,l=2,al=80,cor='f1eee6',ter=[['jan',1,20],['arco',1.4],['jan',1,20],['jan',1,20]],**{'and':[J_(t='jan',j=19,cor='e9e4d6',b=4,w=.42,h=.6,mold='d9d2c0')]},lat=J_(t='jan',j=18,cor='8a6238',b=2,w=.4),topo='telha'),
 dict(n='BB casa rosa do beco',rua=BB,m=[(-1793.1,697.3)],ret=1,l=2,al=78,cor='eba98e',ter=[['jan',1,20],['jan',1,20],['porta',.7,'2b3a33'],['jan',1,20],['jan',1,20]],**{'and':[J_(t='jan',j=19,cor='2b3a33',b=5,w=.3,h=.62,mold='e2ddd0')]},lat=J_(t='jan',j=20,b=5,w=.3,h=.4),topo='telha'),
 dict(n='BB casa branca de venezianas azuis',rua=BB,m=[(-1775,692),(-1772,699)],ret=1,l=2,al=78,cor='f4f2ec',ter=[['jan',1,20],['jan',1,18,'2f5fa8'],['porta',.6,'2f5fa8'],['jan',1,18,'2f5fa8']],**{'and':[J_(t='jan',j=18,cor='2f5fa8',b=4,w=.46,h=.6,mold='cfcabd')]},lat=J_(t='jan',j=18,cor='2f5fa8',b=2,w=.4),topo='telha'),
]
# blocos do condomínio: da rua só se vê a ponta (branca, faixa central de cobogó bege, vigas cinza). O resto espera as fotos da família.
for c in [(-502.4,-491.2),(-479.8,-497.8),(-456.8,-505)]:
    FICHAS.append(dict(n='bloco do condomínio',m=[c],ret=1,cond=1,cor='efede6',ter=[['vao',1],['past',.5,'efede6'],['vao',1]],**{'and':[dict(t='cobogo',cor='cdb892',viga='8f938f',j=16)]},
      lat=dict(t='jan',j=16,b=0,w=.34,ac=1)))

# ---- fim da General Glicério: conjunto Cidade-Jardim Laranjeiras, as dez torres brancas (fotos de março de 2026) ----
RL='Rua das Laranjeiras'; RA='Rua Alice'; RC='Rua do Catete'; CB='Rua General Cristóvão Barcelos'; OM='Rua Professor Ortiz Monteiro'
CJ=lambda n,m,ter,**k: dict(n='CJ '+n,rua=GG,m=m,ret=1,cor=k.pop('cor','f5f4ef'),ter=ter,frisos=k.pop('frisos',1),emb=k.pop('emb','a08468'),sobe=k.pop('sobe',.9),viga=['eceae2',.45],**{'and':[J_(t='faixa',pt=k.pop('pt','pGGp'),ac=1)]},lat=J_(t='faixa',pt='pMpM',ac=1),**k)
_J=['jan',1.3,17]; _j=['jan',.8,16]; _P=['porta',1.2,'2b2c30']; _L=lambda a,b=None:['loja',1.6,a]+([b] if b else [])
FICHAS+=[
 CJ('torre 1 oeste',[(-677.5,877.2)],[_j,_J,_P,_J,_j]),
 CJ('torre 2 oeste',[(-684.0,916.9),(-674.6,914.8)],[_j,_J,_P,_J,_j],pt='pGpGp'),
 CJ('torre 3 oeste',[(-684.9,959.5),(-684.9,959.6)],[_L('3a3b3e'),_L('7a3b32'),_P,_L('3a3b3e')],frisos=0,sobe=0,emb='d8d4c8',mar='eceae2'),
 CJ('torre 4 oeste',[(-686.1,1002.1),(-686.0,1002.0)],[_j,_J,_P,_J,_j],pt='pGpGp',cor='f1efe6'),
 CJ('torre 5 oeste',[(-688.2,1044.5),(-687.0,1044.6)],[_j,_J,_P,_J,_j],cor='efe9da'),
 CJ('torre 1 leste',[(-610.4,878.2),(-609.5,878.5)],[['vao',1],['vao',1],['vao',1]],frisos=0,sobe=0,emb='d8d4c8',mar='eceae2'),
 CJ('torre 2 leste',[(-604.0,918.6),(-604.2,918.5)],[_j,_J,_P,_J,_j],pt='pGpGp'),
 CJ('torre 3 leste',[(-604.8,961.5),(-606.5,959.9)],[_J,_J,_P,_J,_J],emb='9a6f50'),
 CJ('torre 4 leste',[(-604.6,1003.7),(-605.5,1003.8)],[_L('2f3a34'),_L('2f3a34'),_P,_L('5a4a78')],frisos=1,sobe=0,emb='9a6f50',mar='e6e2d6'),
 CJ('torre 5 leste',[(-607.1,1046.1),(-607.3,1046.3)],[_j,_J,_P,_J,_j],cor='f1ede1',pt='pGpGp'),
# Rua das Laranjeiras, da Rua Alice até a Soares Cabral (Street View de março de 2026; lojas sem marca)
 dict(n='RL loja de tijolo baixa',rua=RL,l=1,m=[(-527.2,434.7)],ret=1,cor='9a6a52',ter=[['loja',1.2,'8a4a3a','c9b9a0'],['liso2',.5,'b58468'],['loja',1.2,'8a4a3a','c9b9a0'],['liso2',.5,'b58468']],**{'and':[]},lat=J_(t='liso'),topo='plat'),
 dict(n='RL sobrado de pedra',rua=RL,l=2,m=[(-524.8,427.2)],ret=1,cor='cbb894',ter=[['loja',1,'2f5fa8','2f5fa8'],['porta',.5,'4a4038'],['loja',1,'2f5fa8','2f5fa8']],**{'and':[J_(t='jan',j=19,cor='8a5a44',b=4,w=.45,h=.48,mold='e2d6ba')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='RL sobrado terracota',rua=RL,l=2,m=[(-524.2,420.4)],ret=1,cor='b0714f',ter=[['loja',1,'d8a62c','d8a62c'],['porta',.5,'4a3a30'],['loja',1,'d8a62c','d8a62c']],**{'and':[J_(t='jan',j=19,cor='e6d6b8',b=4,w=.45,h=.48,mold='e6d6b8')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='RL sobrado branco de balaústres',rua=RL,l=2,m=[(-522.4,412.8)],ret=1,cor='ece7da',ter=[['loja',1,'3a3d42','3a3d42'],['porta',.6,'5a4632'],['loja',1,'3a3d42','3a3d42']],**{'and':[J_(t='jan',j=19,cor='6a5a48',b=4,w=.46,h=.48,mold='fbf8ee')]},lat=J_(t='liso'),topo='balaustre',viga=['fbf8ee',.4]),
 dict(n='RL sobrado creme de platibanda',rua=RL,l=2,m=[(-524.6,404.9)],ret=1,cor='e3d3a4',ter=[['loja',1,'c2452f','e9c64a'],['porta',.6,'4a3a30'],['loja',1,'c2452f','e9c64a']],**{'and':[J_(t='jan',j=19,cor='7a5a40',b=4,w=.46,h=.48,mold='f6efd8')]},lat=J_(t='liso'),topo='balaustre',viga=['f6efd8',.4]),
 dict(n='RL sobrado dos arcos verdes',rua=RL,l=2,m=[(-522.6,397.2),(-515.9,398.6)],ret=1,cor='dfe6d6',ter=[['loja',1,'e8e6de','4a6a9c'],['porta',.6,'2f6b45'],['loja',1,'e8e6de','4a6a9c']],**{'and':[J_(t='arco',j=18,cor='2f7a4a',b=3,w=.55,h=.5,mold='ffffff')]},lat=J_(t='liso'),topo='frontao',viga=['ffffff',.45]),
 dict(n='RL sobrado rosa',rua=RL,l=2,m=[(-516.3,391.4)],ret=1,cor='dfa79c',ter=[['loja',1,'5a3a34','5a3a34'],['loja',1,'5a3a34','5a3a34']],**{'and':[J_(t='jan',j=19,cor='6a3a30',b=4,w=.46,h=.48,mold='8a4a40')]},lat=J_(t='liso'),topo='cornija',viga=['8a4a40',.5]),
 dict(n='RL sobrado cinza de sacada',rua=RL,l=2,m=[(-504.5,379.1)],ret=1,cor='a9a49a',ter=[['loja',1,'c2382f','c2382f'],['porta',.6,'2f6b45']],**{'and':[J_(t='jan',j=19,cor='6a625a',b=2,w=.5,h=.48,mold='c9c4ba')]},lat=J_(t='liso'),topo='balaustre'),
 dict(n='RL torre cinza quadriculada',rua=RL,m=[(-519.8,361.1)],ret=1,cor='c3c4c2',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='d6d7d4',b=6,fins=['aeb0ae',.5,6],ac=1)]},lat=J_(t='jan',j=16,b=2),mur=J_(h=.6,cor='b9b6ae',grade=2.8,gc='3c3f40')),
 dict(n='RL prédio branco da loja azul',rua=RL,l=3,m=[(-525.8,340.4),(-522.4,340.2)],ret=1,cor='f2f1ee',ter=[['loja',1,'2f5fa8','e08a2f'],['porta',.5,'3a3d42'],['loja',1,'2f5fa8','e08a2f']],**{'and':[J_(t='jan',j=16,b=5,w=.6)]},lat=J_(t='liso'),topo='frontao'),
 dict(n='RL hospital de vidro escuro',rua=RL,m=[(-534.9,313.0),(-534.4,310.7),(-535.2,313.1),(-539.6,314.9),(-540.3,315.2),(-537.9,316.9)],cor='d9d8d2',ter=[['vidro',1],['vidro',1],['vidro',1]],viga=['b8322c',1.1],**{'and':[J_(t='corrida',j=17,peit='2f353b',b=8,fins=['2b3036',.35,14])]},lat=J_(t='jan',j=17,b=6,w=.5)),
 dict(n='RL prédio creme antigo da esquina',rua=RL,l=4,m=[(-483.0,288.0)],ret=1,cor='e8dcc0',ter=[['loja',1,'2b2d30','2b2d30'],['loja',1,'2b2d30','2b2d30']],**{'and':[J_(t='jan',j=19,cor='b9a88a',b=3,w=.42,h=.66,mold='f3ead2')]},lat=J_(t='jan',j=19,cor='b9a88a',b=5,w=.42,h=.66),topo='cornija',viga=['f3ead2',.5]),
 dict(n='RL prédio creme antigo, corpo maior',rua='Rua Mário Portela',l=5,m=[(-505.7,284.7),(-504.9,284.5),(-508.2,285.5)],ret=1,cor='e8dcc0',ter=[['loja',1,'3a3d42','3a3d42']]*4,**{'and':[J_(t='jan',j=19,cor='b9a88a',b=9,w=.42,h=.66,mold='f3ead2')]},lat=J_(t='jan',j=19,cor='b9a88a',b=4,w=.42,h=.66),topo='cornija',viga=['f3ead2',.5]),
 dict(n='RL prédio de painéis azuis',rua=RL,m=[(-481.0,228.2)],ret=1,cor='dcdfe6',ter=[['vao',1]]*2,**{'and':[J_(t='corrida',j=16,peit='7f94c4',b=4,ac=1)]},lat=J_(t='jan',j=16,b=2),mur=J_(h=.6,cor='c9c4ba',grade=2.6,gc='3c3f40')),
 dict(n='RL prédio bege de janelas em par',rua=RL,m=[(-474.7,219.4)],ret=1,cor='ded4c2',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=.58,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.6,cor='c9c4ba',grade=2.6,gc='3c3f40')),
 dict(n='RL prédio cinza-claro de varanda',rua=RL,m=[(-427.4,337.4),(-429.3,337.2)],ret=1,cor='dedbd2',ter=[['vao',1]]*4,**{'and':[J_(t='jan',j=16,b=6,w=.6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.6,cor='b9b6ae',grade=2.6,gc='2b2c30')),
 dict(n='RL prédio de faixa coral',rua=RL,m=[(-462.0,429.2),(-467.8,428.0)],ret=1,cor='f1eee6',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='d98a70',b=5,fins=['f1eee6',1.6,5],ac=1)]},lat=J_(t='jan',j=16,b=3,cor='ead79a'),mur=J_(h=.6,cor='d9d4c8',grade=2.6,gc='6a5a44')),
 dict(n='RL prédio creme das lojas',rua=RL,m=[(-466.9,453.4),(-466.1,453.0)],ret=1,cor='ddd0b4',ter=[['loja',1,'e9e2d0','2f6ba8'],['loja',1,'e9e2d0','4a4038'],['porta',.5,'4a4038']],viga=['efe8d6',.9],**{'and':[J_(t='jan',j=16,b=5,w=.6,ac=1)]},lat=J_(t='jan',j=16,b=4,ac=1)),
 dict(n='RL loja branca de faixa turquesa',rua=RL,l=1,m=[(-479.3,484.6)],ret=1,cor='f2f2ee',ter=[['vidro',1],['vidro',1],['vidro',1]],viga=['3aa6ae',1.2],**{'and':[]},lat=J_(t='jan',j=17,b=3),topo='plat'),
 dict(n='RL prédio de faixas tijolo e lojas',rua=RL,m=[(-366.9,207.3)],ret=1,cor='f0ede6',ter=[['loja',1,'a8442f','a8442f'],['loja',1,'2f5fa8','2f5fa8'],['porta',.5,'3a3d42'],['loja',1,'a8442f','a8442f'],['loja',1,'4a7a3c','4a7a3c']],viga=['b5503a',.9],**{'and':[J_(t='corrida',j=16,peit='f0ede6',b=12,fins=['b5503a',.3,12],ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio claro do portão largo',rua=RL,m=[(-385.5,228.8)],ret=1,cor='dcdad4',ter=[['ripa',1.6,'d9d7d0'],['ripa',1.6,'d9d7d0'],['vao',1.6]],viga=['efeee8',.9],**{'and':[J_(ate=1,t='terraco',cor='e4e2da'),J_(t='varanda',b=4,pad=[1,0,1,0],par='efeee8',j=16,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio creme de toldos',rua=RL,m=[(-449.8,198.1),(-450.7,198.0)],ret=1,cor='e2dac4',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='e2dac4',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4,ac=1),mur=J_(h=.6,cor='c9c4ba',grade=2.6,gc='3c3f40')),
 dict(n='RL clube de fachada quadriculada',rua=RL,l=2,m=[(-424.6,188.8)],ret=1,cor='e9ebee',ter=[['vidro',1],['vao',1.4],['vidro',1]],**{'and':[J_(t='xadrez',cor='2a4fa8',c2='f4f6f8')]},lat=J_(t='liso'),topo='plat'),
 dict(n='RL prédio branco quadriculado',rua=RL,m=[(-393.1,125.1)],ret=1,cor='ebe9e2',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='ebe9e2',b=6,fins=['f7f5ef',.6,6],ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.6,cor='b9b6ae',grade=2.4,gc='3c3f40')),
 dict(n='RL prédio de tijolinho',rua=RL,m=[(-358.7,96.8),(-359.6,96.4)],ret=1,cor='a8583f',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='a8583f',b=6,fins=['e6dfd0',.4,4],ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=1.2,cor='8a6a50',grade=2.8,gc='2b2c30')),
 dict(n='RL prédio das molduras marrons',rua=RL,m=[(-357.7,183.4),(-358.9,181.9)],ret=1,cor='e6d6bc',ter=[['jan',1,23],['porta',.7,'2b2c30'],['jan',1,23]],emb='6a3a30',sobe=1.6,**{'and':[J_(t='jan',j=16,b=3,w=.55,mold='5a2f28',bico=1,ac=1)]},lat=J_(t='jan',j=16,b=2,ac=1)),
 dict(n='RL prédio de pastilha creme',rua=RL,m=[(-342.6,174.0)],ret=1,cor='e3d6ae',ter=[['ripa',1.4,'34383a'],['ripa',1,'34383a'],['porta',.6,'6b4a30']],viga=['b5653f',.6],**{'and':[J_(t='varanda',b=4,pad=[1,0,0,0],par='c06a45',j=16,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio creme da esquina com toldo',rua=RL,m=[(-324.8,165.5),(-324.3,163.5)],ret=1,cor='e6dab6',ter=[['loja',1,'5a4a34','5a4a34']]*4,**{'and':[J_(t='jan',j=16,b=6,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4,ac=1)),
 dict(n='RL palacete das sacadas de ferro',rua=RL,l=2,m=[(-321.5,88.1)],cor='ddd0b2',base2=['a59a84',1.6],ter=[['jan',1,19,'8a7a62']]*5,**{'and':[J_(t='jan',j=19,cor='8a7a62',b=5,w=.4,h=.72,mold='f0e8d2')]},lat=J_(t='jan',j=19,cor='8a7a62',b=5,w=.4,h=.72,mold='f0e8d2'),topo='balaustre',viga=['f0e8d2',.5]),
 dict(n='RL prédio amarelo de duas cores',rua=RL,m=[(-201.6,116.6),(-203.1,114.2)],ret=1,cor='e6d08a',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=5,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.6,cor='c9c4ba',grade=2.4,gc='4a4038')),
 dict(n='RL mercado baixo',rua=RL,l=1,m=[(-229.3,118.5)],ret=1,cor='b3b2ae',ter=[['vidro',1],['vidro',1],['vidro',1],['liso2',.6,'6fae42']],viga=['8f8e8a',1.4],**{'and':[]},lat=J_(t='liso'),topo='plat'),
 dict(n='RL casarão branco público',rua=RL,l=2,m=[(-247.7,151.6),(-246.4,151.1)],ret=1,cor='efece4',ter=[['jan',1,19,'8a94a0']]*4,**{'and':[J_(t='jan',j=19,cor='8a94a0',b=5,w=.4,h=.7,mold='ffffff')]},lat=J_(t='jan',j=19,cor='8a94a0',b=5,w=.4,h=.7),topo='cornija'),
 dict(n='RL sobradinho branco da esquina',rua=RL,l=2,m=[(-144.7,52.9)],ret=1,cor='eeeae0',ter=[['loja',1,'e9e5da','2f8a5a'],['porta',.6,'4a3a30']],**{'and':[J_(t='jan',j=19,cor='4a86b8',b=3,w=.45,h=.7,mold='ffffff')]},lat=J_(t='jan',j=19,cor='4a86b8',b=3,w=.45,h=.7,mold='ffffff'),topo='balaustre'),
 dict(n='RL prédio das jardineiras de tijolo',rua=RL,m=[(-152.4,74.9)],ret=1,cor='e6e4dc',ter=[['vao',1]]*4,**{'and':[J_(t='varanda',b=4,pad=[1,1,1,1],par='f1efe8',j=17,peit='c0694a')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='d9d6cc',grade=3.2,gc='e6e4dc')),
# Rua das Laranjeiras, da Soares Cabral ao Largo do Machado
 dict(n='RL prédio cinza de esquadria verde',rua=RL,m=[(6.1,-42.4)],ret=1,cor='dfe1dc',ter=[['ripa',1.4,'d9d9d4'],['vao',1],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='dfe1dc',b=6,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio bege de sacada larga',rua=RL,m=[(16.4,-52.5),(16.7,-52.3)],ret=1,cor='d9c6a4',ter=[['vao',1],['porta',.7,'5a3a2a']],viga=['efe8d6',.8],**{'and':[J_(ate=1,t='terraco',cor='d9c6a4'),J_(t='jan',j=16,b=4,w=.6,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio cinza da padaria',rua=RL,m=[(-34.9,-97.9),(-34.5,-98.4)],ret=1,cor='d3d3cd',ter=[['loja',1,'b8322c','b8322c'],['loja',1,'b8322c','b8322c']],viga=['b8322c',.8],**{'and':[J_(t='corrida',j=16,peit='d3d3cd',b=5,fins=['bdbdb6',.5,5],ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio branco escalonado',rua=RL,m=[(24.8,-144.3)],ret=1,cor='f0efea',ter=[['jan',1,16],['porta',.8,'3a3d42'],['jan',1,16]],**{'and':[J_(t='jan',j=16,b=5,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=5)),
 dict(n='RL prédio de lateral branca',rua=RL,m=[(358.9,-240.4),(343.4,-236.2)],ret=1,cor='e6e2d6',ter=[['loja',1,'4a4038','4a4038'],['porta',.5,'3a3d42'],['loja',1,'4a4038','4a4038']],**{'and':[J_(t='corrida',j=16,peit='d9d2c0',b=5,ac=1)]},lat=J_(t='liso')),
 dict(n='RL bar baixo de tijolo',rua=RL,l=1,m=[(369.9,-242.3)],ret=1,cor='8f4a38',ter=[['vao',1],['vao',1]],viga=['4a3028',.8],**{'and':[]},lat=J_(t='liso'),topo='plat'),
 dict(n='RL castelinho de torre azul',rua=RL,l=3,m=[(380.3,-244.8)],ret=1,cor='e3dcc6',base2=['7f96b8',1.4],ter=[['jan',1,20,'5a78a8'],['porta',.7,'4a5f86'],['jan',1,20,'5a78a8']],viga=['7f96b8',.5],**{'and':[J_(t='arco',j=19,cor='5a78a8',b=3,w=.4,h=.6,mold='7f96b8')]},lat=J_(t='jan',j=20,cor='5a78a8',b=3,w=.36,mold='7f96b8'),topo='ameias'),
 dict(n='RL casarão bege ornado',rua=RL,l=2,m=[(397.1,-252.7)],ret=1,cor='d6c3a0',ter=[['jan',1,19,'8a7a62']]*4,**{'and':[J_(t='jan',j=19,cor='8a7a62',b=4,w=.42,h=.55,mold='efe4c8')]},lat=J_(t='jan',j=19,cor='8a7a62',b=4,w=.4,h=.55,mold='efe4c8'),topo='cornija',mur=J_(h=1,cor='c9b890',grade=2.4,gc='4a4a48')),
 dict(n='RL edifício creme de janelas salientes',rua=RL,m=[(434.5,-265.4)],ret=1,cor='ecdcae',ter=[['vao',1],['jan',1,16],['porta',1.2,'2b2c30'],['jan',1,16],['vao',1]],viga=['e0d2a6',.8],**{'and':[J_(t='jan',j=16,b=9,w=.55,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=6),mur=J_(h=.6,cor='c9b890',grade=3,gc='3a3a3a',seg=[['m',4],['por',.8,'3a3a3a'],['m',4]])),
 dict(n='RL mercado antigo do arco',rua=RL,l=1,m=[(485.0,-276.5)],ret=1,cor='cda86a',ter=[['liso',3],['arco',1],['liso',.6]],**{'and':[]},lat=J_(t='liso'),topo='telha',molde='b9a98a'),
 dict(n='RL sobrado azul',rua=RL,l=3,m=[(503.6,-283.6),(504.7,-281.0)],ret=1,cor='2f55a8',ter=[['jan',1,18,'f2f2ee'],['porta',.7,'f2f2ee']],**{'and':[J_(t='jan',j=18,cor='f2f2ee',b=2,w=.5,h=.55,mold='f2f2ee')]},lat=J_(t='liso'),topo='cornija',viga=['f2f2ee',.35]),
 dict(n='RL loja cinza e laranja',rua=RL,l=1,m=[(558.1,-261.9)],ret=1,cor='4a4f58',ter=[['vidro',1],['vidro',1]],viga=['e0702c',1.1],**{'and':[]},lat=J_(t='liso'),topo='curvo'),
 dict(n='RL sobrado branco de guirlanda',rua=RL,l=2,m=[(567.5,-261.3)],ret=1,cor='ebe6da',ter=[['loja',1,'e9e5da','3a3d42'],['loja',1,'e9e5da','3a3d42']],**{'and':[J_(t='jan',j=19,cor='8a8a84',b=2,w=.42,h=.55,mold='ffffff')]},lat=J_(t='liso'),topo='balaustre'),
 dict(n='RL prédio branco de caixas',rua=RL,m=[(547.7,-247.5)],ret=1,cor='f4f3ee',ter=[['vao',1],['vao',1]],**{'and':[J_(t='jan',j=16,b=4,w=.62,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=2.2,cor='d9ceb4',grade=3,gc='4a4a48')),
 dict(n='RL prédio de faixas azul-claras',rua=RL,m=[(526.8,-293.9)],ret=1,cor='e3ddd0',ter=[['loja',1,'c9a24a','2b2d30'],['loja',1,'2f4a7a','2f4a7a'],['loja',1,'2b2d30','2b2d30']],viga=['7f98c0',.7],**{'and':[J_(t='corrida',j=16,peit='e3ddd0',b=5,fins=['7f98c0',.4,3],ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio antigo de sacadinhas',rua=RL,m=[(545.8,-301.0)],ret=1,cor='ded3cd',ter=[['jan',1,19,'8a8078'],['porta',.7,'4a3a30'],['jan',1,19,'8a8078']],**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='efe8e0',j=19,cor='c9beb6')]},lat=J_(t='jan',j=19,b=5,w=.3),topo='cornija',mur=J_(h=1.7,cor='cfc8bc')),
 dict(n='RL casa de saúde bege',rua=RL,m=[(561.8,-307.7)],ret=1,cor='ddc9a4',ter=[['liso',1],['garagem',1.2,'6a625a']],**{'and':[J_(t='jan',j=20,b=4,w=.38)]},lat=J_(t='jan',j=20,b=4,w=.36),topo='cornija'),
 dict(n='RL torre azul e branca estreita',rua=RL,m=[(593.3,-320.4)],ret=1,cor='4a86a8',ter=[['ripa',1,'3a3a3a']],**{'and':[J_(t='corrida',j=16,peit='f0efea',b=2,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='RL predinho verde',rua=RL,l=3,m=[(600.9,-323.4)],ret=1,cor='5f8a4a',ter=[['jan',1,18,'f0f0ea'],['porta',.6,'3a5a30']],viga=['e6e6d8',.35],**{'and':[J_(t='jan',j=18,cor='f0f0ea',b=2,w=.5)]},lat=J_(t='liso'),topo='plat',mur=J_(h=1.4,cor='5f8a4a',grade=2.8,gc='2b2c30')),
 dict(n='RL prédio de vidro fumê',rua=RL,m=[(605.7,-330.9)],ret=1,cor='6a5f50',ter=[['vao',1],['ripa',1,'8a8a88']],viga=['2f55a8',.9],**{'and':[J_(t='corrida',j=17,peit='3a3a38',b=4,h=.8)]},lat=J_(t='liso'),topo='plat'),
 dict(n='RL prédio areia de lojas',rua=RL,m=[(619.8,-326.0)],ret=1,cor='d3cabb',ter=[['loja',1,'c0602c','c0602c'],['loja',1,'8a3a2c','8a3a2c'],['porta',.5,'3a3d42']],**{'and':[J_(t='jan',j=16,b=5,w=.52,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL prédio de terraços e jardineiras',rua=RL,m=[(701.5,-356.1)],ret=1,cor='efece4',ter=[['ripa',1,'2f4a7a'],['ripa',1,'2f4a7a'],['vao',1]],viga=['efece4',.9],**{'and':[J_(ate=1,t='terraco',cor='d9d6cc'),J_(t='varanda',b=3,pad=[1,1,1],par='f4f2ec',j=17,cor='9a5a48',peit='f4f2ec')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='RL casarão amarelo do largo',rua=RL,l=2,m=[(716.3,-356.3),(716.6,-355.7),(722.1,-363.4),(722.8,-360.4)],ret=1,cor='e8c04a',base2=['8a8478',1.6],ter=[['jan',1,19,'2f4a8c'],['jan',1,19,'2f4a8c'],['porta',.9,'2f4a8c'],['jan',1,19,'2f4a8c'],['jan',1,19,'2f4a8c']],viga=['f6f0dc',.6],molde='f6f0dc',**{'and':[J_(t='jan',j=19,cor='2f4a8c',b=5,w=.42,h=.55,mold='f6f0dc')]},lat=J_(t='jan',j=19,cor='2f4a8c',b=4,w=.4,h=.55,mold='f6f0dc'),topo='balaustre'),
 dict(n='RL prédio amarelo das lojas',rua=RL,m=[(725.8,-301.9),(724.5,-304.6)],ret=1,cor='e3c05c',ter=[['loja',1,'2f6ba8','2f6ba8'],['loja',1,'7a4a2c','c9a24a'],['porta',.5,'3a3d42'],['loja',1,'3a3d42','3a3d42'],['loja',1,'4a7a3c','4a7a3c']],viga=['efe8d6',.6],**{'and':[J_(t='corrida',j=16,peit='e3c05c',b=8,fins=['c9ccd0',1.1,2],ac=1)]},lat=J_(t='jan',j=16,b=4)),
# Ruas Paissandu, Silveira Martins, Buarque de Macedo e Bento Lisboa (Street View de 2024 a 2026)
 dict(n='PS prédio branco de fitas',rua='Rua Paissandu',m=[(516.1, 265.6)],ret=1,cor='eceae5',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='eceae5',b=6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='PS predinho caramelo de portas verdes',rua='Rua Paissandu',m=[(530.5, 260.1)],ret=1,cor='c99a62',ter=[['garagem',1,'2f6a4c'],['garagem',1,'2f6a4c'],['porta',.7,'2f6a4c']],**{'and':[J_(t='jan',j=16,b=3,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.4,cor='c9c4ba',grade=2.4,gc='2f5a44')),
 dict(n='PS casa dos arcos de pedra',rua='Rua Paissandu',l=2,m=[(548.6,304.7),(549.7,304.7)],ret=1,cor='c98a86',ter=[['arco',1],['arco',1],['arco',1]],molde='8f8a7e',base2=['8f8a7e',3.4],**{'and':[J_(t='jan',j=18,cor='8a4a3c',b=4,w=.45,h=.5)]},lat=J_(t='jan',j=18,cor='8a4a3c',b=4,w=.4,h=.5),topo='telha',mur=J_(h=1.7,cor='8a857a',base='pedra')),
 dict(n='PS prédio branco de sacadas largas',rua='Rua Paissandu',m=[(537.0, 318.9)],ret=1,cor='eeece6',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=4,pad=[1,1,1,1],par='f3f1eb',j=17)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='PS prédio claro do jardim',rua='Rua Paissandu',m=[(762.1, 105.6)],ret=1,cor='e2e0da',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=6,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='PS prédio de vidraças empilhadas',rua='Rua Paissandu',m=[(787.5, 187.8)],ret=1,cor='d3c6b4',ter=[['jan',1,20],['jan',1,20],['porta',.8,'5a3a2a']],**{'and':[J_(t='varanda',b=3,pad=[0,0,1],par='d3c6b4',j=17,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='PS casa amarela de colunas',rua='Rua Paissandu',l=2,m=[(779.5,190.8)],ret=1,cor='e3cf9c',ter=[['arco',1],['arco',1]],viga=['f6efdc',.45],molde='f6efdc',**{'and':[J_(t='jan',j=19,cor='8a7a62',b=3,w=.42,h=.55,mold='f6efdc')]},lat=J_(t='jan',j=19,cor='8a7a62',b=4,w=.4,h=.5,mold='f6efdc'),topo='balaustre',mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='PS prédio branco de peitoril de tijolo',rua='Rua Paissandu',m=[(1026.3, 15.6), (1027.9, 16.2)],ret=1,cor='e9e7e2',ter=[['loja',1,'2b2d30','2b2d30'],['loja',1,'e0602c','2b2d30'],['loja',1,'2b2d30','2b2d30']],**{'and':[J_(t='corrida',j=16,peit='a8684a',b=6,ac=1,fins=['e9e7e2',.4,1])]},lat=J_(t='liso'),viga=['efede8',.7]),
 dict(n='PS prédio branco do cobogó',rua='Rua Paissandu',m=[(1030.5, 57.9), (1032.3, 57.2)],ret=1,cor='e9e6df',ter=[['loja',1,'2f8a7a','2f8a7a'],['loja',1,'c2382f','3a332c'],['vao',1]],**{'and':[J_(t='jan',j=16,b=5,w=.5,ac=1,fins=['8a3f34',1.1,1])]},lat=J_(t='jan',j=16,b=4),viga=['d9d4c8',.6]),
 dict(n='SM prédio branco de sacadas arredondadas',rua='Rua Silveira Martins',m=[(945.6, -1098.6)],ret=1,cor='e6e2da',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=3,pad=[0,1,0],par='e6e2da',j=17,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SM prédio de pastilha branca e cinza',rua='Rua Silveira Martins',m=[(958.2, -1100.1)],ret=1,cor='d3d6d8',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SM prédio claro de sacadas floridas',rua='Rua Silveira Martins',m=[(963.2, -1045.5)],ret=1,cor='cfcfca',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='cfcfca',b=6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.2,cor='6aa6cf',grade=2.6,gc='4a4a48')),
 dict(n='SM prédio branco da vizinhança',rua='Rua Silveira Martins',m=[(962.8, -1054.4)],ret=1,cor='e6e4df',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='e6e4df',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.2,cor='6aa6cf',grade=2.6,gc='4a4a48')),
 dict(n='SM prédio de faixas azul-bebê',rua='Rua Silveira Martins',m=[(1302.7, -1138.0)],ret=1,cor='e3e4e6',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='a9c6e0',b=5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SM prédio de concreto de varandas fundas',rua='Rua Silveira Martins',m=[(1328.7, -1141.3)],ret=1,cor='c3bfb2',ter=[['vao',1]]*3,**{'and':[J_(ate=2,t='terraco',cor='c3bfb2'),J_(t='varanda',b=5,pad=[0,1,0,1,0],par='c3bfb2',j=17)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BM predinho branco da marquise verde',rua='Rua Buarque de Macedo',m=[(1163.6, -687.9)],ret=1,cor='d9d6d0',ter=[['loja',1,'2b2d30','3a332c'],['loja',1,'2b2d30','3a332c'],['ripa',.8,'5a4a38']],**{'and':[J_(t='jan',j=16,b=5,w=0.42,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['7fae9c',.8]),
 dict(n='BM prédio rosado de janela curva',rua='Rua Buarque de Macedo',m=[(1148.6, -692.0)],ret=1,cor='e0cbbd',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=3,w=.6,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BM prédio marrom de vidraças',rua='Rua Buarque de Macedo',m=[(1163.6, -741.9), (1174.5, -734.4)],ret=1,cor='b8a488',ter=[['vidro',1],['vidro',1],['vidro',1]],**{'and':[J_(t='corrida',j=17,peit='b8a488',b=4,fins=['4a3f38',.6,4],ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['2f5a4c',1]),
 dict(n='BM prédio branco dos coqueiros',rua='Rua Buarque de Macedo',m=[(1304.2, -590.1)],ret=1,cor='e3dfd8',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=6,w=0.52,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BM prédio de fitas lilás',rua='Rua Buarque de Macedo',m=[(1287.6, -601.9)],ret=1,cor='e0d8dc',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='b8a4b4',b=5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BM prédio de pastilha com loja',rua='Rua Buarque de Macedo',m=[(1322.6, -638.2)],ret=1,cor='b3b5b2',ter=[['loja',1.4,'e9e7e1','3a3d42'],['porta',.5,'3a3d42']],**{'and':[J_(t='jan',j=17,b=2,w=.8,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='BM prédio branco de treliça nas sacadas',rua='Rua Buarque de Macedo',m=[(1339.8, -632.1), (1339.5, -630.4)],ret=1,cor='efede8',ter=[['vao',1],['vidro',1],['vidro',1]],**{'and':[J_(t='varanda',b=4,pad=[1,0,1,1],par='f6f5f1',j=17)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BL galpão creme do portão em arco',rua='Rua Bento Lisboa',l=1,m=[(775.3,-862.0)],ret=1,cor='e6dcb8',ter=[['liso',1],['garagem',.9,'b3a88a'],['liso',1]],molde='cfc4a0',**{'and':[]},lat=J_(t='liso'),topo='telha'),
 dict(n='BL predinho verde de sacadas',rua='Rua Bento Lisboa',l=4,m=[(779.4,-871.1)],ret=1,cor='7fae92',ter=[['loja',1.4,'2b2d30','2b2d30'],['porta',.6,'2b2d30']],**{'and':[J_(t='varanda',b=2,pad=[1,1],par='7fae92',j=16)]},lat=J_(t='liso'),topo='telha'),
 dict(n='BL prédio cinza de faixas brancas',rua='Rua Bento Lisboa',m=[(782.5, -881.7)],ret=1,cor='c6cad6',ter=[['vao',1],['vao',1]],**{'and':[J_(t='jan',j=16,b=5,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BL prédio cinza-rosado do portão',rua='Rua Bento Lisboa',m=[(839.7, -867.8)],ret=1,cor='d0c8c6',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
# Ruas Barão do Flamengo, Pinheiro Machado, Soares Cabral, Mário Portela, Esteves Júnior e trechos do Catete (Street View de 2024 a 2026)
 dict(n='BF prédio branco de faixas marrons',rua='Rua Barão do Flamengo',m=[(1193.1,-178.9)],ret=1,cor='e6e3dc',ter=[['garagem',1.1,'5a4438'],['vidro',1],['vao',.6]],**{'and':[J_(t='corrida',j=17,peit='e6e3dc',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='BF prédio branco de pilares marrons',rua='Rua Barão do Flamengo',m=[(1219.9,-177.9)],ret=1,cor='efede8',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='efede8',b=6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.4,cor='6a5042',grade=2.6,gc='3a3a3a')),
 dict(n='BF prédio comprido de pastilha',rua='Rua Barão do Flamengo',m=[(1189.0,-130.0)],cor='d5d6d4',ter=[['loja',1,'e6e2da','3a3d42'],['loja',1,'b8453a','3a3d42'],['loja',1,'2f5a4c','3a3d42'],['porta',.4,'3a3d42']],**{'and':[J_(t='jan',j=16,b=10,w=.6,ac=1)]},lat=J_(t='jan',j=16,b=6),viga=['c9c6be',.8]),
 dict(n='PM prédio de concreto em faixas',rua='Rua Pinheiro Machado',m=[(288.6,103.2)],ret=1,cor='a9a59c',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=17,peit='b9b5ab',b=5,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.5,cor='b9b6ae',grade=2.4,gc='3a3a3a')),
 dict(n='PM torre branca e vermelha',rua='Rua Pinheiro Machado',m=[(301.1,120.6)],ret=1,cor='ece9e2',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='9a4a3c',b=4,fins=['f2f0ea',.7,3],ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='PM prédio branco de varanda verde',rua='Rua Pinheiro Machado',m=[(368.1,496.8)],ret=1,cor='ecebe6',ter=[['vao',1],['ripa',1,'c9c4ba'],['vao',1]],**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='8fb8a4',j=16)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PM prédio branco do jardim',rua='Rua Pinheiro Machado',m=[(372.4,533.3)],ret=1,cor='f0eeea',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=5,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='SC prédio creme de miolo marrom',rua='Rua Soares Cabral',m=[(-109.1,137.8)],ret=1,cor='e3dac4',ter=[['jan',1],['porta',.6,'5a4a38'],['jan',1]],**{'and':[J_(t='jan',j=16,b=5,w=.5,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='8a7a64',grade=1.8,gc='4a3f34')),
 dict(n='SC prédio branco de pastilha no meio',rua='Rua Soares Cabral',m=[(-115.5,108.9)],ret=1,cor='eceae6',ter=[['garagem',1,'8d9094'],['garagem',1,'8d9094'],['porta',.9,'e6e6e4']],**{'and':[J_(t='corrida',j=16,peit='eceae6',b=4,fins=['9aa0a4',1.4,4])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='SC prédio de tijolo e laje cinza',rua='Rua Soares Cabral',m=[(-117.7,98.2)],ret=1,cor='9c5a48',ter=[['ripa',1,'6a5a4e'],['vao',1]],**{'and':[J_(t='jan',j=16,b=3,w=.6,mold='e6e2da',ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['a9a8a2',1.2]),
 dict(n='SC prédio de faixas atrás da hera',rua='Rua Soares Cabral',m=[(-46.8,105.4)],ret=1,cor='d9d8d4',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='cfcfca',b=8,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=2.6,cor='4f7a3c')),
 dict(n='SC prédio branco de varandas na ponta',rua='Rua Soares Cabral',m=[(-51.3,181.4)],ret=1,cor='eeece6',ter=[['vao',1],['garagem',1,'8a8478']],**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='f3f1ec',j=16)]},lat=J_(t='liso')),
 dict(n='SC casarão verde de portas brancas',rua='Rua Soares Cabral',l=3,m=[(-83.9,154.4)],ret=1,cor='6fa04c',ter=[['liso',1]]*4,**{'and':[J_(t='jan',j=19,cor='f2f0ea',b=5,w=.45,h=.66,mold='ffffff')]},lat=J_(t='jan',j=19,cor='f2f0ea',b=4,w=.4,h=.6),topo='cornija',viga=['ffffff',.4]),
 dict(n='SC prédio cinza de colunas claras',rua='Rua Soares Cabral',m=[(11.2,229.0)],ret=1,cor='b4b6ae',ter=[['vidro',1],['porta',.6,'3a3d42'],['vidro',1]],**{'and':[J_(t='corrida',j=16,peit='a9ada2',b=4,fins=['d9d8d2',.4,4],ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='5f8a48')),
 dict(n='SC prédio creme de varanda curva',rua='Rua Soares Cabral',m=[(51.4,189.3)],ret=1,cor='e2dccb',ter=[['jan',1],['porta',.7,'4a4038'],['jan',1]],**{'and':[J_(t='varanda',curva=1,b=5,pad=[0,1,1,1,0],par='eee9da',j=16)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='b9b6ae',grade=1.9,gc='2f5a48')),
 dict(n='MP torre bege de cobogó',rua='Rua Mário Portela',m=[(-674.2,196.0)],ret=1,cor='cdbfa6',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=17,peit='b9a888',b=5,fins=['cdbfa6',1.1,5],ac=1)]},lat=J_(t='jan',j=16,b=5,ac=1),mur=J_(h=.7,cor='b9b6ae',grade=2.6,gc='2b2c30')),
 dict(n='MP casa rosa de base de pedra',rua='Rua Mário Portela',l=2,m=[(-580.8,281.6)],ret=1,cor='d9857c',base2=['a89e8c',2.6],ter=[['liso2',1.2,'a89e8c'],['porta',.5,'5a3a2a'],['liso2',1.2,'a89e8c']],**{'and':[J_(t='jan',j=19,cor='eceae4',b=3,w=.4,h=.6,mold='e9e5da')]},lat=J_(t='liso'),topo='cornija',viga=['d9d3c4',.4]),
 dict(n='AL casa creme das grades verdes',rua=AL,l=1,m=[(-331.5,301.6)],ret=1,cor='e6dcc8',ter=[['porta',.7,'2f6a62'],['jan',1],['jan',1]],**{'and':[]},lat=J_(t='liso'),topo='telha'),
 dict(n='EJ escola lilás de janelas em arco',rua='Rua Esteves Júnior',l=2,al=100,m=[(621.4,-61.4)],cor='cdb6c6',ter=[['arco',1]]*7,**{'and':[J_(t='arco',j=19,cor='e9e4e0',b=9,w=.38,h=.6,mold='f4f1ee')]},lat=J_(t='arco',j=19,cor='e9e4e0',b=4,w=.38,h=.6,mold='f4f1ee'),topo='cornija',viga=['f4f1ee',.5],mur=J_(h=.6,cor='a89e90',grade=1.9,gc='4a4038')),
 dict(n='RC torre verde-clara',rua=RC,m=[(976.8,-257.3)],ret=1,cor='bccfa0',ter=[['loja',1,'2b3a5a','3a3d42'],['loja',1,'e6e2da','3a3d42'],['porta',.4,'3a3d42']],**{'and':[J_(t='jan',j=16,b=6,w=.5,ac=1)]},lat=J_(t='liso')),
 dict(n='RC torre de faixas vermelhas',rua=RC,m=[(976.4,-234.0)],ret=1,cor='ece6e0',ter=[['loja',1,'3a3d42','3a3d42'],['loja',1,'3a3d42','3a3d42']],**{'and':[J_(t='corrida',j=16,peit='b8564a',b=4,ac=1)]},lat=J_(t='liso')),
 dict(n='RC edifício grande da praça',rua=RC,m=[(1081.3,-296.9)],cor='d6d3c8',ter=[['vao',1]]*6,**{'and':[J_(t='corrida',j=16,peit='c9c6ba',b=14,fins=['d6d3c8',.35,14],ac=1)]},lat=J_(t='jan',j=16,b=5),viga=['c2beb2',1]),
 dict(n='RC torre bege de janelas largas',rua=RC,m=[(1084.9,-1188.5)],ret=1,cor='d8c9ae',ter=[['loja',1,'c2382f','3a3d42'],['loja',1,'c2382f','3a3d42']],**{'and':[J_(t='jan',j=16,b=4,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=2)),
 dict(n='RC sobrado cinza de três andares e arcos',rua=RC,l=3,m=[(1080.3,-1198.9)],ret=1,cor='c4bba8',ter=[['loja',1,'24459a','3a3d42'],['loja',1,'24459a','3a3d42']],**{'and':[J_(t='arco',j=18,cor='8fa8c4',b=5,w=.5,h=.6,mold='efe8d6')]},lat=J_(t='liso'),topo='cornija',viga=['24459a',.7]),
 dict(n='RC sobrado cinza de frontão',rua=RC,l=2,m=[(1083.3,-1210.5)],ret=1,cor='b9b2a2',ter=[['loja',1,'24459a','3a3d42'],['loja',1,'24459a','3a3d42']],**{'and':[J_(t='jan',j=19,cor='8a8f96',b=4,w=.45,h=.66,mold='efe8d6')]},lat=J_(t='liso'),topo='balaustre',viga=['24459a',.7]),
 dict(n='RC sobradinho vermelho',rua=RC,l=2,m=[(1079.9,-1216.1)],ret=1,cor='cf4632',ter=[['loja',1,'d8b22c','3a3d42']],**{'and':[J_(t='arco',j=19,cor='efe8d6',b=2,w=.45,h=.62,mold='f3ead2')]},lat=J_(t='liso'),topo='frontao'),
 dict(n='RC sobradinho rosa',rua=RC,l=2,m=[(1075.2,-1219.5)],ret=1,cor='dca79c',ter=[['loja',1,'b8453a','3a3d42']],**{'and':[J_(t='jan',j=19,cor='e9e4da',b=2,w=.45,h=.62,mold='f6efe4')]},lat=J_(t='liso'),topo='cornija'),
# Ruas Almirante Tamandaré, Machado de Assis, Coelho Neto, Corrêa Dutra, Andrade Pertence, Ferreira Viana e Leite Leal (Street View de março de 2026)
 dict(n='AT sobradinho salmão',rua='Rua Almirante Tamandaré',l=2,m=[(1127.1,-286.7)],ret=1,cor='e0a488',ter=[["garagem",1,"5a5048"]],**{'and':[J_(t='jan',j=19,cor='e9e4da',b=2,w=.4,h=.55,mold='eec4ae')]},lat=J_(t='liso'),base2=['8a3a34',1.1],topo='telha'),
 dict(n='AT prédio creme de faixas',rua='Rua Almirante Tamandaré',m=[(1145.4,-246.1)],ret=1,cor='e3dccb',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='e9e3d4',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AT prédio creme de janela saliente',rua='Rua Almirante Tamandaré',m=[(1132.9,-238.9)],ret=1,cor='e2d6bf',ter=[["jan",.8],["garagem",1,"4a3a34"]],**{'and':[J_(t='jan',j=16,b=2,w=0.7,ac=1,bico=1)]},lat=J_(t='jan',j=16,b=4),base2=['a8654c',1.1]),
 dict(n='AT prédio creme de base marrom',rua='Rua Almirante Tamandaré',m=[(1201.3,-298.2)],ret=1,cor='e6e0d2',ter=[["jan",1],["porta",.6,"5a3a2a"],["jan",1]],**{'and':[J_(t='corrida',j=16,peit='e6e0d2',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),base2=['9a5a3c',1.1]),
 dict(n='AT prédio de pastilha azul',rua='Rua Almirante Tamandaré',m=[(1215.2,-302.6)],ret=1,cor='dfe0dc',ter=[["vao",1],["porta",.7,"4a4a4a"],["vao",1]],**{'and':[J_(t='corrida',j=16,peit='8fa6cc',b=3,ac=1,fins=['e9e9e4', 0.4, 3])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AT prédio branco das grades',rua='Rua Almirante Tamandaré',m=[(1229.2,-304.3)],ret=1,cor='ecebe6',ter=[["garagem",1,"8d9094"],["garagem",1,"8d9094"]],**{'and':[J_(t='corrida',j=16,peit='ecebe6',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='AT prédio branco comprido',rua='Rua Almirante Tamandaré',m=[(1226.6,-245.2)],ret=1,cor='eceae2',ter=[["vao",1]]*4,**{'and':[J_(t='jan',j=16,b=6,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AT prédio branco da entrada marrom',rua='Rua Almirante Tamandaré',m=[(1209.1,-244.3)],ret=1,cor='efeee9',ter=[["ripa",1,"8a4a34"],["porta",.6,"3a3d42"]],**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MA mercado de ripas',rua='Rua Machado de Assis',m=[(1117.1,-361.9)],ret=1,cor='b9b8b0',ter=[["loja",1,"5a3044","c9a878"]]*3,**{'and':[J_(t='liso')]},lat=J_(t='liso'),viga=['5a3044',1.1]),
 dict(n='MA prédio claro sobre a loja',rua='Rua Machado de Assis',m=[(1098.3,-359.2)],ret=1,cor='d3d6c8',ter=[["loja",1,"5a3044","c9a878"],["porta",.4,"3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='d3d6c8',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['5a3044',.9]),
 dict(n='MA prédio bege da pérgula',rua='Rua Machado de Assis',m=[(1080.6,-400.6)],ret=1,cor='cdbfa8',ter=[["loja",1,"5a4438","3a332c"],["loja",1,"5a4438","3a332c"]],**{'and':[J_(t='jan',j=16,b=5,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['8a7458',.6]),
 dict(n='MA prédio branco de grades na faixa',rua='Rua Machado de Assis',m=[(1262.0,-381.5)],ret=1,cor='e9e6de',ter=[["loja",1,"2b3a34","2b2d30"],["loja",1,"2b3a34","2b2d30"]],**{'and':[J_(t='corrida',j=16,peit='e6ddd2',b=6,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='MA prédio creme de janela saliente',rua='Rua Machado de Assis',m=[(1246.2,-435.5)],ret=1,cor='d9dccb',ter=[["jan",1],["porta",.4,"2f5a48"]],**{'and':[J_(t='jan',j=16,b=2,w=0.7,ac=1,bico=1)]},lat=J_(t='jan',j=16,b=4),base2=['9cb89a',1.1]),
 dict(n='MA prédio lilás-claro',rua='Rua Machado de Assis',m=[(1259.7,-438.4)],ret=1,cor='e4e4ec',ter=[["jan",1],["porta",.8,"4a4a4a"],["jan",1]],**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MA prédio da garagem de ripas pretas',rua='Rua Machado de Assis',m=[(1279.5,-442.9)],ret=1,cor='ecebe8',ter=[["ripa",1,"2b2d30"],["ripa",1,"2b2d30"],["garagem",.7,"c9c9c4"]],**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='f0efeb')]},lat=J_(t='jan',j=16,b=4),viga=['2b2d30',1.4]),
 dict(n='CN prédio branco de varandas corridas',rua='Rua Coelho Neto',m=[(425.0,277.0)],ret=1,cor='efeeea',ter=[["ripa",1,"d9d8d4"]]*3,**{'and':[J_(t='varanda',j=16,b=4,pad=[1, 1, 1, 1],par='f4f3ef')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CN torre de sacadas marrons',rua='Rua Coelho Neto',m=[(376.5,221.5)],ret=1,cor='e0d6c6',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 0, 1],par='8a5a44')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CN prédio claro da mureta terracota',rua='Rua Coelho Neto',m=[(410.4,209.6)],ret=1,cor='dcd8d2',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='b8654c')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CD prédio azul-claro',rua='Rua Corrêa Dutra',m=[(1170.4,-821.1)],ret=1,cor='b9d2da',ter=[["vao",1]]*4,**{'and':[J_(t='jan',j=16,b=6,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.7,cor='c9c4ba',grade=2.2,gc='3a3a3a')),
 dict(n='CD prédio de moldura azul',rua='Rua Corrêa Dutra',m=[(1173.2,-859.9)],ret=1,cor='8fb0cc',ter=[["loja",1,"2f5fa8","3a3d42"],["porta",.4,"3a3d42"],["loja",1,"5a4a9a","3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='dfe2dc',b=4,ac=1,fins=['8fb0cc', 0.35, 4])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='CD prédio de pastilha preta e branca',rua='Rua Corrêa Dutra',m=[(1187.6,-855.7)],ret=1,cor='c3c4c0',ter=[["porta",.4,"2b2d30"],["liso",.6],["porta",.8,"5a4a38"]],**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1,mold='e9e7e1')]},lat=J_(t='jan',j=16,b=4),base2=['b9ae98',1.1]),
 dict(n='CD hotel de toldos brancos',rua='Rua Corrêa Dutra',m=[(1338.5,-754.3)],ret=1,cor='a8564c',ter=[["vidro",1],["vidro",1],["porta",.6,"5a3a2a"]],**{'and':[J_(t='jan',j=16,b=6,w=0.6,ac=1,mold='f2f0ea')]},lat=J_(t='jan',j=16,b=4),viga=['d9d6ce',1]),
 dict(n='CD prédio branco da garagem',rua='Rua Corrêa Dutra',m=[(1312.4,-765.3)],ret=1,cor='eeece6',ter=[["garagem",1,"d9d6ce"],["garagem",1,"d9d6ce"]],**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='CD prédio de painéis lilases',rua='Rua Corrêa Dutra',m=[(954.3,-879.1)],ret=1,cor='e2dfdc',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='a6a0bc',b=4,ac=1,fins=['e9e7e4', 0.5, 4])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CD prédio branco estreito',rua='Rua Corrêa Dutra',m=[(932.3,-887.1)],ret=1,cor='efeeea',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=3,w=0.6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CD prédio das plantas pendentes',rua='Rua Corrêa Dutra',m=[(920.2,-941.9)],ret=1,cor='d6cbb4',ter=[["ripa",1,"d9d4c8"]]*3,**{'and':[J_(t='corrida',j=16,peit='d6cbb4',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['5f8a48',1.3]),
 dict(n='CD prédio branco de varandas',rua='Rua Corrêa Dutra',m=[(955.9,-929.6)],ret=1,cor='dfe0e2',ter=[["ripa",1,"c9c9c6"]]*3,**{'and':[J_(t='varanda',j=16,b=5,pad=[0, 1, 1, 0, 1],par='e6e6e6')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MP prédio de sacadas de madeira',rua='Rua Marquês de Pinedo',m=[(418.9,417.2)],ret=1,cor='e6e0d6',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=2,pad=[1, 1],par='b08a64')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AP prédio branco de vidraças',rua='Rua Andrade Pertence',m=[(1009.9,-1179.0)],ret=1,cor='e6e6e4',ter=[["vao",1],["ripa",1,"b9ae98"]],**{'and':[J_(t='corrida',j=16,peit='e6e6e4',b=2,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AP prédio amarelo',rua='Rua Andrade Pertence',m=[(1004.3,-1170.1)],ret=1,cor='d9c088',ter=[["vao",1],["porta",.6,"5a2f2a"],["vao",1]],**{'and':[J_(t='corrida',j=16,peit='d9c49a',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AP prédio cinza de grade verde',rua='Rua Andrade Pertence',m=[(995.4,-1164.7)],ret=1,cor='c6c8ca',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.3,cor='b9b6ae',grade=2.8,gc='2f5a48')),
 dict(n='AP prédio de concreto em grelha',rua='Rua Andrade Pertence',m=[(975.4,-1200.7)],ret=1,cor='b0aca4',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='c3bfb6',b=4,ac=1,fins=['b0aca4', 0.4, 4])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AP prédio bege',rua='Rua Andrade Pertence',m=[(990.0,-1208.1)],ret=1,cor='d9ceb6',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=5,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AC prédio creme antigo',rua='Rua Álvaro Chaves',m=[(219.5,191.4)],ret=1,cor='e6e2d4',ter=[["jan",1],["porta",.6,"3a3d42"],["jan",1],["jan",1]],**{'and':[J_(t='jan',j=16,b=8,w=0.42,ac=1)]},lat=J_(t='jan',j=16,b=4),base2=['9a968c',1.1],mur=J_(h=.6,cor='c9c4ba',grade=1.9,gc='3a3a3a')),
 dict(n='FV prédio de granilite',rua='Rua Ferreira Viana',m=[(1229.6,-953.9)],ret=1,cor='b9b5ac',ter=[["vao",1],["porta",.6,"4a3a30"],["vao",1]],**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1,mold='d9d6ce')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='FV predinho creme de balaústres',rua='Rua Ferreira Viana',m=[(1241.9,-951.7)],ret=1,cor='e9dfc0',ter=[["jan",1],["porta",.6,"4a3a30"],["jan",1]],**{'and':[J_(t='jan',j=19,cor='6a7078',b=4,w=.4,h=.6,mold='f6efda')]},lat=J_(t='jan',j=16,b=4),base2=['a9bcc4',1.1],topo='cornija'),
 dict(n='LL casario laranja de telhado',rua='Rua Leite Leal',l=2,m=[(-246.4,203.1)],ret=1,cor='c98a58',ter=[["jan",1]]*4,**{'and':[J_(t='jan',j=19,cor='e9dcc4',b=6,w=.45,h=.6,mold='e9c89a')]},lat=J_(t='jan',j=16,b=4),topo='telha',mur=J_(h=2.2,cor='b9bcc0')),
 dict(n='LL casarão bege de arcos',rua='Rua Leite Leal',l=2,m=[(-263.9,252.9)],ret=1,cor='e2cda6',ter=[["arco",1],["arco",1]],**{'and':[J_(t='jan',j=19,cor='c9a878',b=3,w=.42,h=.6,mold='f0e2c4')]},lat=J_(t='jan',j=16,b=4),topo='telha',mur=J_(h=2,cor='8a8278')),
 dict(n='LL casa branca de sacadinhas',rua='Rua Leite Leal',l=2,m=[(-272.9,240.5)],ret=1,cor='f0efec',ter=[["garagem",1.6,"2b2d30"],["porta",.4,"2b2d30"]],**{'and':[J_(t='varanda',j=19,b=2,pad=[1,1],par='2b2d30')]},lat=J_(t='jan',j=16,b=4),viga=['a9aa9e',.6],topo='plat'),
# Marquesa de Santos, Gago Coutinho, Moura Brasil, Ribeiro de Almeida, Luiz Cantanhede, Barão de Icaraí, Cruz Lima, Marquês de Paraná e Fernando Osório (Street View de 2021 a 2026)
 dict(n='MS torre bege de sacadas',rua='Rua Marquesa de Santos',m=[(630.3,-502.3)],ret=1,cor='cfc4b0',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='d9cfbc')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MS prédio branco de barras escuras',rua='Rua Marquesa de Santos',m=[(621.1,-518.9)],ret=1,cor='e6e4de',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='e6e4de',b=4,ac=1,fins=['4a4844', 0.6, 4])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MS prédio de vidro da base azul',rua='Rua Marquesa de Santos',m=[(613.2,-474.4)],ret=1,cor='d9dcd9',ter=[["liso2",1,"8fc4d6"],["liso2",1,"8fc4d6"]],**{'and':[J_(t='corrida',j=17,peit='c9cfcc',b=3)]},lat=J_(t='liso')),
 dict(n='MS prédio rosado de venezianas brancas',rua='Rua Marquesa de Santos',m=[(556.1,-472.9)],ret=1,cor='b8958a',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=19,cor='f0eee8',b=6,w=.42,h=.5,mold='e6dcd4')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='GC predinho bege antigo',rua='Rua Gago Coutinho',m=[(635.1,-419.0)],ret=1,cor='c9bda6',ter=[["jan",1]]*4,**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.3,cor='8a857a')),
 dict(n='GC lojinha branca da oficina',rua='Rua Gago Coutinho',l=2,m=[(646.2,-380.3)],ret=1,cor='e3e1dc',ter=[["garagem",1.2,"8a5a3c"],["loja",1,"7a2430","2b2d30"]],**{'and':[J_(t='liso')]},lat=J_(t='liso'),topo='plat'),
 dict(n='GC prédio de pastilha verde-clara',rua='Rua Gago Coutinho',m=[(641.5,-355.4)],ret=1,cor='c6ccc0',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=6,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.4,cor='b9b6ae',grade=2.4,gc='3f6a52')),
 dict(n='MB prédio branco da esquina',rua='Rua Moura Brasil',m=[(79.7,146.1)],ret=1,cor='eceae4',ter=[["jan",1],["porta",.5,"5a4a38"]],**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MB torre branca de jardineiras',rua='Rua Moura Brasil',m=[(71.6,140.4)],ret=1,cor='e9e8e0',ter=[["garagem",1.2,"6a5a48"],["porta",.6,"3a3d42"]],**{'and':[J_(t='varanda',j=16,b=2,pad=[1, 1],par='dfe0d6')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='MB casa amarelo-esverdeada',rua='Rua Moura Brasil',l=1,m=[(67.0,134.0)],ret=1,cor='cfcf86',ter=[["jan",1],["porta",.6,"3a3d42"]],**{'and':[]},lat=J_(t='liso'),topo='telha',mur=J_(h=1.7,cor='cfcf86')),
 dict(n='MB prédio branco de faixas pretas',rua='Rua Moura Brasil',m=[(115.3,102.4)],ret=1,cor='f0efec',ter=[["ripa",1,"6a625a"],["porta",.6,"4a3a30"],["ripa",1,"6a625a"]],**{'and':[J_(t='varanda',j=16,b=4,pad=[1, 0, 1, 1],par='3a3d44')]},lat=J_(t='jan',j=16,b=4),viga=['2f3238',.5]),
 dict(n='RD casarão amarelo de sacadas de ferro',rua='Rua Ribeiro de Almeida',l=2,m=[(-81.0,-96.8)],ret=1,cor='eee3a4',ter=[["porta",.8,"4a3a30"],["jan",1],["porta",.8,"4a3a30"],["jan",1]],**{'and':[J_(t='jan',j=19,cor='4a4a4a',b=4,w=0.45,h=0.68,mold='b9b0a4')]},lat=J_(t='liso'),al=95,topo='cornija',viga=['f6f1dc',.4]),
 dict(n='RD prédio creme de janelas largas',rua='Rua Ribeiro de Almeida',m=[(-49.0,-115.0)],ret=1,cor='e6dcb4',ter=[["garagem",1,"8a8478"],["jan",1]],**{'and':[J_(t='corrida',j=16,peit='e6dcb4',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='LC predinho branco de janela azul',rua='Rua Professor Luiz Cantanhede',m=[(-542.6,806.0)],ret=1,cor='e2e3e4',ter=[["jan",1],["jan",1]],**{'and':[J_(t='jan',j=16,cor='4a78b8',b=3,w=.4,mold='4a78b8')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=2.4,cor='4f7a3c')),
 dict(n='LC prédio branco-esverdeado',rua='Rua Professor Luiz Cantanhede',m=[(-539.6,787.5)],ret=1,cor='dde3da',ter=[["garagem",.8,"3a3d42"],["liso",1],["jan",1]],**{'and':[J_(t='corrida',j=16,peit='dde3da',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='LC prédio de base de pedra rosada',rua='Rua Professor Luiz Cantanhede',m=[(-501.0,796.8)],ret=1,cor='d9cdb8',ter=[["liso2",1,"b08a78"],["porta",.4,"3a2a24"],["liso2",1.4,"b08a78"]],**{'and':[J_(t='varanda',j=16,b=2,pad=[1, 1],par='b08a78')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='BI prédio branco de sacadas compridas',rua='Rua Barão de Icaraí',m=[(1267.4,553.1)],ret=1,cor='ecebe6',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=4,pad=[1, 1, 1, 1],par='f3f2ee')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.7,cor='7a7f6e',grade=1.4,gc='3a3a3a')),
 dict(n='BI casarão branco de janelas vinho',rua='Rua Barão de Icaraí',l=2,m=[(1296.0,564.0)],ret=1,cor='e9e6dd',ter=[["jan",1],["porta",.7,"7a2430"],["jan",1]],**{'and':[J_(t='jan',j=19,cor='7a2f34',b=4,w=0.4,h=0.62,mold='d9d4c6')]},lat=J_(t='liso'),al=85,topo='balaustre',mur=J_(h=.7,cor='c9c6bc',grade=1.7,gc='8a2a34')),
 dict(n='BI predinho creme de varanda de azulejo',rua='Rua Barão de Icaraí',m=[(1299.7,568.5)],ret=1,cor='e2dccb',ter=[["jan",1],["porta",.6,"5a3a2a"]],**{'and':[J_(t='varanda',j=16,b=2,pad=[1, 1],par='b9b4a4')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='BI prédio branco de rasgos compridos',rua='Rua Barão de Icaraí',m=[(1265.4,602.8)],ret=1,cor='f1f0ec',ter=[["ripa",1,"d9d6ce"],["porta",.8,"4a4a4a"],["vao",1]],**{'and':[J_(t='varanda',j=17,b=4,pad=[1,1,1,1],par='f6f5f2')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.3,cor='c9c4ba',grade=2.2,gc='6a5a44')),
 dict(n='CL prédio creme da esquina',rua='Rua Cruz Lima',m=[(1291.6,353.5)],ret=1,cor='ddd6c6',ter=[["liso",1],["porta",1,"3a3430"],["liso",.8]],**{'and':[J_(t='jan',j=16,b=4,w=0.42,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='CL prédio creme vizinho',rua='Rua Cruz Lima',m=[(1276.5,337.6)],ret=1,cor='e3dccb',ter=[["jan",1],["jan",1]],**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CL prédio bege de fundos',rua='Rua Cruz Lima',m=[(1305.2,295.3)],ret=1,cor='d9c49c',ter=[["garagem",1,"8a6a48"],["garagem",1,"8a6a48"]],**{'and':[J_(t='jan',j=16,b=4,w=0.35,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='MQ prédio azul-claro',rua='Rua Marquês de Paraná',m=[(1101.6,478.5)],ret=1,cor='b4c3d9',ter=[["ripa",1,"d9d6ce"]]*2,**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='MQ prédio branco e amarelo',rua='Rua Marquês de Paraná',m=[(1125.6,488.6)],ret=1,cor='e9e7e0',ter=[["jan",1],["porta",.8,"a8854a"],["jan",1]],**{'and':[J_(t='corrida',j=16,peit='e6d9a8',b=3,ac=1,fins=['e9e7e0', 1.2, 3])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='MQ casarão vinho de molduras brancas',rua='Rua Marquês de Paraná',l=3,m=[(1137.4,498.9)],ret=1,cor='93405e',ter=[["arco",1],["arco",1],["arco",1]],**{'and':[J_(t='jan',j=19,cor='a8683c',b=3,w=0.5,h=0.6,mold='e6dccb')]},lat=J_(t='liso'),topo='cornija',viga=['e6dccb',.4]),
 dict(n='MQ prédio creme de frisos',rua='Rua Marquês de Paraná',m=[(1126.9,529.5)],ret=1,cor='e0d8c4',ter=[["jan",1],["jan",1]],**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['8a7a64',.3],mur=J_(h=2,cor='d9cfba')),
 dict(n='MQ prédio cinza-lilás',rua='Rua Marquês de Paraná',m=[(1096.5,529.7)],ret=1,cor='cfced6',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=6,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='FO edifício bege da entrada escura',rua='Rua Fernando Osório',m=[(1199.5,292.8)],ret=1,cor='d9cdb4',ter=[["jan",1],["porta",1,"2b332e"],["jan",1]],**{'and':[J_(t='jan',j=16,b=5,w=0.42,ac=1)]},lat=J_(t='jan',j=16,b=4),base2=['3f4a42',.9]),
 dict(n='FO prédio creme de base marrom',rua='Rua Fernando Osório',m=[(1211.7,269.3)],ret=1,cor='e6dcb8',ter=[["jan",1],["jan",1],["porta",.7,"3a2a24"]],**{'and':[J_(t='corrida',j=16,peit='e6dcb8',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),base2=['8a5444',.7]),
# Belisário Távora, Cardoso Júnior e Almirante Salgado (Street View de 2024 a 2026)
 dict(n='BT prédio creme de vigas',rua='Rua Belisário Távora',m=[(-745.6,1174.5)],ret=1,cor='cfc9b4',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='cfc9b4',b=6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1,cor='c9c4ba',grade=1.4,gc='3a3a3a')),
 dict(n='BT prédio branco atrás do muro',rua='Rua Belisário Távora',m=[(-582.0,1210.1)],ret=1,cor='eceae6',ter=[["liso",1]]*3,**{'and':[J_(t='corrida',j=16,peit='eceae6',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=2.4,cor='d6d6d2')),
 dict(n='CJ casa creme de janelas brancas',rua='Rua Cardoso Júnior',m=[(-385.5,543.5)],ret=1,cor='e3d8b8',ter=[["jan",1],["porta",.5,"5a3a2a"],["jan",1]],**{'and':[J_(t='jan',j=19,cor='f0eee8',b=3,w=0.42,h=0.6,mold='f3efe2')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='CJ predinho areia de sacada',rua='Rua Cardoso Júnior',m=[(-384.9,526.6)],ret=1,cor='d9c6a8',ter=[["jan",1],["jan",1],["porta",.6,"4a3a30"]],**{'and':[J_(t='varanda',j=19,b=2,pad=[1,1],par='d9c6a8')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='CJ predinho cinza de azulejo',rua='Rua Cardoso Júnior',m=[(-269.0,436.5)],ret=1,cor='9aa3a4',ter=[["garagem",1.2,"a8453a"],["porta",.4,"a8453a"]],**{'and':[J_(t='jan',j=19,cor='e9e9e6',b=2,w=0.42,h=0.6,mold='c3c9c9')]},lat=J_(t='jan',j=19,b=2)),
 dict(n='CJ casa azul atrás do muro',rua='Rua Cardoso Júnior',l=1,m=[(-259.8,430.7)],ret=1,cor='5f8ac2',ter=[["jan",1],["porta",.5,"d9d9d4"]],**{'and':[]},lat=J_(t='liso'),topo='telha',mur=J_(h=2,cor='a8a295')),
 dict(n='CJ casa bege de arcos',rua='Rua Cardoso Júnior',m=[(-248.3,415.7)],ret=1,cor='d6c29c',ter=[["liso",1],["porta",.6,"c9c9c4"],["liso",1]],**{'and':[J_(t='arco',j=18,cor='8a7a60',b=3,w=.55,h=.6,mold='e6d6b4')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.8,cor='a8a295')),
 dict(n='AS casa de pedra e ocre',rua='Rua Almirante Salgado',m=[(-845.3,429.2)],ret=1,cor='b9b5a8',ter=[["porta",.5,"d9d9d6"],["garagem",1.2,"e6e6e4"],["porta",.5,"d9d9d6"]],**{'and':[J_(t='arco',j=18,cor='7a7468',b=2,w=.5,h=.6,mold='d99a34')]},lat=J_(t='jan',j=16,b=4),viga=['d99a34',.4],base2=['a39b8a',2.2]),
 dict(n='AS casa antiga de beiral',rua='Rua Almirante Salgado',m=[(-839.7,416.3)],ret=1,cor='c3b096',ter=[["garagem",1,"5a5a58"],["liso2",.8,"a39b8a"]],**{'and':[J_(t='arco',j=18,cor='7a3a2a',b=3,w=.4,h=.55,mold='d9c9ac')]},lat=J_(t='jan',j=16,b=4),topo='telha',base2=['a39b8a',2]),
 dict(n='AS casa azulada do muro de tijolo',rua='Rua Almirante Salgado',m=[(-880.2,408.8)],ret=1,cor='b4c3cf',ter=[["jan",1],["porta",.5,"5a3a2a"],["jan",1]],**{'and':[J_(t='jan',j=19,cor='e9e9e6',b=4,w=0.42,h=0.6,mold='dfe6ea')]},lat=J_(t='jan',j=16,b=4),topo='telha',mur=J_(h=2.2,cor='a88a72')),
# Laranjeiras, Paissandu, Baependi, Catete e vizinhas, segunda leva (Street View de 2024 a 2026)
 dict(n='RP prédio claro das árvores',rua='Rua Paissandu',m=[(640.4,263.8)],ret=1,cor='e6e3da',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='RP prédio claro vizinho',rua='Rua Paissandu',m=[(656.3,269.7)],ret=1,cor='e9e6e0',ter=[["garagem",1,"8d9094"],["vao",1]],**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BB prédio verde-água de janelas corridas',rua='Rua Conde de Baependi',m=[(729.2,-136.7)],ret=1,cor='bccfc4',ter=[["garagem",1,"8a857a"],["garagem",1,"8a857a"]],**{'and':[J_(t='corrida',j=16,peit='bccfc4',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BB prédio branco do portão azul',rua='Rua Conde de Baependi',m=[(701.9,-132.1)],ret=1,cor='e9eae8',ter=[["liso2",1,"2f4a7a"],["porta",.6,"2f4a7a"],["liso2",1,"2f4a7a"]],**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='AB prédio da marquise azul',rua='Rua Marquês de Abrantes',m=[(1021.4,-40.9)],ret=1,cor='e6e0c8',ter=[["loja",1,"2f5f9a","3a3d42"],["loja",1,"3f7a5a","3a3d42"]],**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='AB torre bege do recuo',rua='Rua Marquês de Abrantes',m=[(1006.2,-50.9)],ret=1,cor='c6b294',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AB prédio creme em grelha com lojas',rua='Rua Marquês de Abrantes',m=[(1021.4,-70.8)],ret=1,cor='d9d4c4',ter=[["loja",1,"2b3a34","3a3d42"],["loja",1,"3f7a5a","3a3d42"],["loja",1,"2b2d30","3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='d3cdbb',b=5,ac=1,fins=['e0dbcc', 0.4, 5])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='AB prédio azul e branco de janela saliente',rua='Rua Marquês de Abrantes',m=[(964.5,679.4)],ret=1,cor='7f9fcb',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.7,ac=1,bico=1,mold='f2f2ee')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='AB prédio branco do pinheiro',rua='Rua Marquês de Abrantes',m=[(984.2,704.5)],ret=1,cor='ece8df',ter=[["liso",1],["jan",1],["porta",.6,"3a3d42"],["jan",1]],**{'and':[J_(t='jan',j=16,b=6,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='AB prédio branco e ocre',rua='Rua Marquês de Abrantes',m=[(970.0,702.3)],ret=1,cor='d8c08a',ter=[["loja",1,"2f5fa8","3a3d42"],["loja",1,"2f5fa8","3a3d42"]],**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1,mold='f0ece2')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='RP prédio de sacadas verde-água',rua='Rua Paissandu',m=[(485.6,339.5)],ret=1,cor='e6e0d0',ter=[["ripa",1,"b99a74"],["ripa",1,"b99a74"]],**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='b9d3c8')]},lat=J_(t='jan',j=16,b=4),viga=['c9a884',1],mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='RP prédio de sacadas pretas',rua='Rua Paissandu',m=[(466.0,350.5)],ret=1,cor='edeeee',ter=[["vidro",1],["porta",.6,"3a3d42"],["garagem",.8,"b9bbbd"]],**{'and':[J_(t='varanda',j=16,b=2,pad=[1, 1],par='2b2f36')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='TL prédio de pastilha azulada',rua='Rua Ministro Tavares de Lira',m=[(826.1,-249.3)],ret=1,cor='aebfcb',ter=[["loja",1,"5a3a7a","3a3d42"],["loja",1,"c2382f","3a3d42"],["loja",1,"3f7a5a","3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='5f7396',b=5,ac=1,fins=['ecebe6', 0.5, 5])]},lat=J_(t='jan',j=16,b=4),viga=['5f8a70',.5]),
 dict(n='TL prédio creme de grades',rua='Rua Ministro Tavares de Lira',m=[(816.2,-289.6)],ret=1,cor='e6e1d3',ter=[["loja",1,"d8b22c","3a3d42"],["loja",1,"2f5fa8","3a3d42"],["loja",1,"4a7a4a","3a3d42"]],**{'and':[J_(t='jan',j=16,b=6,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['d9d4c6',.8]),
 dict(n='GC prédio branco de listra azul',rua='Rua Gago Coutinho',m=[(550.6,-396.2)],ret=1,cor='ececea',ter=[["porta",.7,"4a3a30"],["porta",.7,"4a3a30"]],**{'and':[J_(t='jan',j=16,b=2,w=0.5,ac=1,mold='5f8ac2')]},lat=J_(t='jan',j=16,b=4),viga=['8a7458',.4]),
 dict(n='GC prédio branco do corredor',rua='Rua Gago Coutinho',m=[(559.1,-409.5)],ret=1,cor='e9ebee',ter=[["garagem",1,"8d9094"],["garagem",1,"8d9094"]],**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='BL prédio branco de garagem de ripas',rua='Rua Bento Lisboa',m=[(785.7,-1002.3)],ret=1,cor='dfdbd3',ter=[["ripa",1,"5a4a40"],["ripa",1,"5a4a40"],["ripa",1,"5a4a40"]],**{'and':[J_(t='varanda',j=16,b=4,pad=[0, 1, 1, 0],par='b9bfa8')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='BL prédio branco de vãos grandes',rua='Rua Bento Lisboa',m=[(779.1,-1023.3)],ret=1,cor='e6e5e0',ter=[["ripa",1,"8a7458"],["ripa",1,"8a7458"]],**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 0, 1],par='c9c6b8')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='LM torre branca da papelaria',rua=RL,m=[(801.4,-329.9)],ret=1,cor='eeebe2',ter=[["loja",1.4,"d8a62c","3a3d42"],["porta",.5,"3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='eeebe2',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['d9d6ce',.5]),
 dict(n='LM predinho branco dos fundos',rua=RL,m=[(790.9,-326.5)],ret=1,cor='e9e8e4',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='e9e8e4',b=2,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='LM loja branca de moldura escura',rua=RL,l=1,m=[(774.2,-344.2)],ret=1,cor='f2f1ee',ter=[["loja",1,"4a4038","3a3d42"],["loja",1,"4a4038","3a3d42"]],**{'and':[]},lat=J_(t='liso'),topo='plat'),
 dict(n='RL prédio creme das duas lojas',rua=RL,m=[(425.5,-196.9)],ret=1,cor='e9e3d3',ter=[["loja",1,"b8322c","3a3d42"],["loja",1,"4f8a4a","3a3d42"]],**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='RL predinho estreito verde-água',rua=RL,m=[(410.4,-189.2)],ret=1,cor='a9d0c8',ter=[["loja",1,"2b2d30","3a3d42"]],**{'and':[J_(t='jan',j=16,b=2,w=0.6,ac=1,mold='e9efec')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='RL sobradão branco de sacadas de ferro',rua=RL,l=3,m=[(396.0,-195.1)],ret=1,cor='e3e0d6',ter=[["porta",.8,"5a4a3a"],["arco",1],["porta",.8,"5a4a3a"]],**{'and':[J_(t='jan',j=19,cor='5a5048',b=3,w=0.5,h=0.68,mold='f3f0e6')]},lat=J_(t='liso'),topo='balaustre',viga=['f3f0e6',.4],mur=J_(h=.7,cor='b9b2a4',grade=1.8,gc='3a3a3a')),
 dict(n='RL prédio bege de faixas arroxeadas',rua=RL,m=[(384.5,-179.4)],ret=1,cor='ddd2be',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='8a7484',b=4,ac=1,fins=['ddd2be', 0.8, 4])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.9,cor='a8a295',grade=1.7,gc='4a4038')),
 dict(n='EJ prédio de pastilha cinza',rua='Rua Esteves Júnior',m=[(569.1,0.4)],ret=1,cor='b9bdc3',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=3,w=0.6,ac=1,bico=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.3,cor='c9c4ba',grade=2,gc='8d8a84')),
 dict(n='EJ predinho salmão de venezianas',rua='Rua Esteves Júnior',l=3,m=[(552.5,2.5)],ret=1,cor='d9a98e',ter=[["jan",1],["porta",.5,"4a3a30"],["garagem",.8,"5a4a40"]],**{'and':[J_(t='jan',j=19,cor='efece4',b=4,w=0.4,h=0.55,mold='e6c4ae')]},lat=J_(t='jan',j=16,b=4),topo='cornija',mur=J_(h=.6,cor='c9a894',grade=1.6,gc='4a4a4a')),
 dict(n='EJ casa branca de janelas redondas',rua='Rua Esteves Júnior',m=[(579.9,-2.6)],ret=1,cor='e9e6df',ter=[["arco",1],["arco",1]],**{'and':[J_(t='jan',j=16,b=2,w=0.6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.4,cor='c9c4ba',grade=1.8,gc='4a4a4a')),
 dict(n='RL prédio bege de nervuras',rua=RL,m=[(-52.9,-6.6)],ret=1,cor='cfc6b6',ter=[["ripa",1,"3a3d42"],["ripa",1,"3a3d42"],["ripa",1,"3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='c6bcaa',b=4,ac=1,fins=['d9d0c0', 0.35, 4])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='RL prédio branco da garagem',rua=RL,m=[(-66.6,6.5)],ret=1,cor='eceae4',ter=[["garagem",1,"b9bbbd"],["jan",1],["jan",1]],**{'and':[J_(t='jan',j=16,b=5,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='RL prédio branco de sacadas corridas',rua=RL,m=[(-170.3,88.5)],ret=1,cor='ecebe6',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='f2f1ed')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='RL prédio coral e branco',rua=RL,m=[(-159.3,104.3)],ret=1,cor='e9e4de',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 0, 1],par='d9896c')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SC torre branca de terraços',rua='Rua Soares Cabral',m=[(51.7,283.9)],ret=1,cor='eeedea',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=17,b=3,pad=[1,1,1],par='f6f5f2')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='3f6a52')),
 dict(n='SC prédio branco atrás das palmeiras',rua='Rua Soares Cabral',m=[(40.6,260.0)],ret=1,cor='f0eeea',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.2,gc='e6e6e4')),
 dict(n='SC prédio de sacadas de vidro verde',rua='Rua Soares Cabral',m=[(29.4,254.1)],ret=1,cor='d6d0bc',ter=[["vidro",1],["porta",.8,"4a7a70"],["vidro",1]],**{'and':[J_(t='varanda',curva=1,j=16,b=2,pad=[1, 1],par='9cc4b4')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.2,gc='e6e6e4')),
 dict(n='RP prédio branco de toldos laranja',rua='Rua Paissandu',m=[(398.6,387.1)],ret=1,cor='e9e8e4',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='d9896c',b=4,ac=1,fins=['efeeea', 0.5, 4])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='RP prédio branco de sacadas largas',rua='Rua Paissandu',m=[(376.0,394.3)],ret=1,cor='edeae4',ter=[["liso",1],["ripa",1,"8a7458"]],**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='f3f1ec')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='RP prédio cinza-azulado',rua='Rua Paissandu',m=[(413.4,372.7)],ret=1,cor='b4bccb',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='e6e6e6',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='BB prédio branco do colégio',rua='Rua Conde de Baependi',m=[(791.4,-196.3)],ret=1,cor='e9e6dc',ter=[["jan",1],["porta",.6,"3a4a7a"],["jan",1]],**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.2,gc='2f4a7a')),
 dict(n='BB prédio amarelo de colunas brancas',rua='Rua Conde de Baependi',m=[(807.7,-199.1)],ret=1,cor='d9b96a',ter=[["ripa",1,"8a5a3c"],["ripa",1,"8a5a3c"],["ripa",1,"8a5a3c"]],**{'and':[J_(t='jan',j=16,b=4,w=0.6,ac=1,mold='f3efe2')]},lat=J_(t='jan',j=16,b=4),viga=['e6d29a',.5]),
 dict(n='BB prédio branco de molduras azuis',rua='Rua Conde de Baependi',m=[(820.7,-205.0)],ret=1,cor='eef0f2',ter=[["garagem",1,"b9bbbd"],["garagem",1,"b9bbbd"]],**{'and':[J_(t='corrida',j=16,peit='eef0f2',b=3,ac=1,fins=['3f6ab8', 0.3, 3])]},lat=J_(t='jan',j=16,b=4),viga=['3f6ab8',.4]),
 dict(n='RP predinho branco do estacionamento',rua='Rua Paissandu',m=[(922.1,131.5)],ret=1,cor='ecebe6',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='ecebe6',b=2,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='RP prédio de concreto com lojas',rua='Rua Paissandu',m=[(898.4,139.1)],ret=1,cor='b4a894',ter=[["loja",1,"b8322c","3a3d42"],["loja",1,"3a3d42","3a3d42"],["loja",1,"d8a62c","3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='a89c88',b=5,ac=1,fins=['c3b8a4', 0.4, 5])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PC prédio branco sobre o muro de pedra',rua='Rua Paulo Cezar de Andrade',m=[(420.2,-321.0)],ret=1,cor='ecebe8',ter=[["liso2",1,"9a8468"]]*3,**{'and':[J_(t='varanda',j=16,b=4,pad=[0, 1, 1, 0],par='f3f2ef')]},lat=J_(t='jan',j=16,b=4),base2=['9a8468',2.6]),
 dict(n='PC prédio branco da esquina',rua='Rua Paulo Cezar de Andrade',m=[(423.3,-319.7)],ret=1,cor='e9e8e4',ter=[["jan",1],["porta",.6,"5a3a2a"],["jan",1]],**{'and':[J_(t='jan',j=16,b=5,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),base2=['8d8a84',1.6]),
 dict(n='BB prédio cinza-claro de sacadas',rua='Rua Conde de Baependi',m=[(895.3,-222.0)],ret=1,cor='d3d2ca',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=4,pad=[1, 1, 0, 1],par='cfcdc4')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='BB torre branca de sacadas redondas',rua='Rua Conde de Baependi',m=[(917.8,-226.9)],ret=1,cor='eef0f2',ter=[["arco",1],["arco",1],["arco",1]],**{'and':[J_(t='varanda',j=18,b=3,pad=[1,1,1],par='f6f7f8',curva=1)]},lat=J_(t='jan',j=16,b=4),viga=['e3e6e9',.6]),
 dict(n='BB prédio branco de sacadas em bico',rua='Rua Conde de Baependi',m=[(945.0,-223.7)],ret=1,cor='e6e4da',ter=[["vao",1],["garagem",1,"8d9094"]],**{'and':[J_(t='varanda',j=16,b=3,pad=[0, 1, 1],par='d9d6ca')]},lat=J_(t='jan',j=16,b=4)),
 dict(n='DD prédio branco do restaurante',rua='Rua Dois de Dezembro',m=[(1084.4,-530.1)],ret=1,cor='eceae6',ter=[["loja",1.4,"2b2d30","2b2d30"],["vao",1]],**{'and':[J_(t='corrida',j=16,peit='eceae6',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio branco e verde',rua='Rua Dois de Dezembro',m=[(1097.4,-527.2)],ret=1,cor='dfe6df',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='EH prédio creme do muro de hera',rua='Rua Eugênio Hussek',m=[(291.4,-218.3)],ret=1,cor='ddd6c8',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.8,cor='5f7a48')),
 dict(n='EH prédio creme vizinho',rua='Rua Eugênio Hussek',m=[(314.9,-241.0)],ret=1,cor='e0d9ca',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.8,cor='5f7a48')),
 dict(n='SM prédio branco de sacadas vermelhas',rua='Rua Silveira Martins',m=[(827.3,-1094.1)],ret=1,cor='e9e6df',ter=[["vao",1],["porta",.7,"3a3d42"],["vao",1]],**{'and':[J_(t='varanda',j=16,b=4,pad=[1, 1, 0, 1],par='b8483c')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SM prédio creme do muro baixo',rua='Rua Silveira Martins',m=[(850.6,-1091.0)],ret=1,cor='e3dccb',ter=[["jan",1],["jan",1]],**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SM prédio lilás de colunas',rua='Rua Silveira Martins',m=[(976.5,-1091.4)],ret=1,cor='d6cdd3',ter=[["ripa",1,"e6e6e4"],["ripa",1,"e6e6e4"]],**{'and':[J_(t='corrida',j=16,peit='b9b4c6',b=3,ac=1,fins=['8f98b9', 0.4, 3])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.2,gc='e6e6e4')),
 dict(n='SM prédio branco de sacadas compridas',rua='Rua Silveira Martins',m=[(993.2,-1103.1)],ret=1,cor='e6e4de',ter=[["ripa",1,"e0dfda"],["ripa",1,"e0dfda"]],**{'and':[J_(t='varanda',j=16,b=2,pad=[1, 1],par='d9d7cf')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='AR prédio das floreiras pendentes',rua='Rua Artur Bernardes',m=[(910.5,-761.0)],ret=1,cor='cdbfb4',ter=[["ripa",1,"8a7a64"],["ripa",1,"8a7a64"]],**{'and':[J_(t='jan',j=16,b=4,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['5f8a48',1.2],mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='AR prédio rosado de janelas corridas',rua='Rua Artur Bernardes',m=[(927.0,-765.7)],ret=1,cor='c9b4ab',ter=[["ripa",1,"8a7a64"],["porta",.7,"4a3f34"]],**{'and':[J_(t='corrida',j=16,peit='cbb8ae',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='AR prédio de sacadas curvas amarelas',rua='Rua Artur Bernardes',m=[(942.6,-760.0)],ret=1,cor='d6d8d6',ter=[["vidro",1],["vidro",1]],**{'and':[J_(t='varanda',curva=1,j=16,b=2,pad=[1, 1],par='dcc489')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='DD prédio branco de grade verde',rua='Rua Dois de Dezembro',m=[(844.0,-604.8)],ret=1,cor='e6e4dc',ter=[["vidro",1],["porta",.7,"3a3d42"],["vao",1]],**{'and':[J_(t='jan',j=16,b=5,w=0.55,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='3f6a52')),
 dict(n='DD prédio branco de janelinhas',rua='Rua Dois de Dezembro',m=[(821.8,-622.3)],ret=1,cor='eceae4',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=3,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio creme de colunas',rua='Rua Dois de Dezembro',m=[(845.3,-610.8)],ret=1,cor='dbd6c8',ter=[["vao",1]]*3,**{'and':[J_(t='corrida',j=16,peit='dbd6c8',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio creme de faixas claras',rua='Rua Dois de Dezembro',m=[(919.1,-648.4)],ret=1,cor='d6cbb9',ter=[["vao",1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio estreito de tijolinho',rua='Rua Dois de Dezembro',m=[(944.5,-634.7)],ret=1,cor='dfe2e4',ter=[["ripa",1,"8a4a3a"],["porta",.6,"3a3d42"]],**{'and':[J_(t='corrida',j=16,peit='b98a64',b=2,ac=1,fins=['9ab0c9', 0.3, 2])]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio branco das trepadeiras',rua='Rua Dois de Dezembro',m=[(957.7,-636.2)],ret=1,cor='e3e0da',ter=[["vao",1]]*3,**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='d9d6ce')]},lat=J_(t='jan',j=16,b=4),viga=['c9a89c',1],mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
 dict(n='CN prédio creme de toldinhos',rua='Rua Coelho Neto',m=[(310.2,295.3)],ret=1,cor='ddd3c0',ter=[["arco",1],["jan",1],["arco",1]],**{'and':[J_(t='jan',j=16,b=5,w=0.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='CN sobradinho amarelo e vermelho',rua='Rua Coelho Neto',l=2,m=[(329.5,287.4)],ret=1,cor='e0b23c',ter=[["garagem",1.2,"a82c28"],["porta",.5,"a82c28"]],**{'and':[J_(t='jan',j=19,cor='a82c28',b=2,w=0.4,h=0.5,mold='e6c25a')]},lat=J_(t='liso'),topo='telha',mur=J_(h=1.3,cor='d9942c',grade=1.2,gc='a82c28')),
 dict(n='CN prédio cinza-azulado de garagem',rua='Rua Coelho Neto',m=[(338.3,280.3)],ret=1,cor='b9c6ce',ter=[["garagem",1.4,"8a7a64"],["porta",.5,"8a7a64"]],**{'and':[J_(t='corrida',j=16,peit='a9b9c4',b=3,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['8a3a34',.5]),
 dict(n='VC predinho bege das grades',rua='Rua Visconde do Cruzeiro',m=[(1002.2,223.6)],ret=1,cor='d3bf9c',ter=[["jan",1],["jan",1],["porta",.6,"3a3d42"]],**{'and':[J_(t='jan',j=19,cor='8a8478',b=4,w=0.3,h=0.42,mold='d9c9ac')]},lat=J_(t='jan',j=16,b=4),base2=['e3ddcf',2.6]),
 dict(n='VC prédio claro da porta de madeira',rua='Rua Visconde do Cruzeiro',m=[(1028.8,227.0)],ret=1,cor='dcdad2',ter=[["porta",.6,"6a3a28"],["jan",1]],**{'and':[J_(t='jan',j=16,b=4,w=0.4,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='SV colégio de molduras azuis',rua='Rua São Salvador',m=[(821.5,-28.4)],ret=1,cor='eef0f2',ter=[["liso2",1,"3f8ab0"],["porta",.5,"2f4a9a"],["liso2",1,"d9d86a"]],**{'and':[J_(t='jan',j=16,b=4,w=0.45,ac=1,mold='3f6ac8')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=1.6,cor='e9eaec')),
 dict(n='SV prédio de sacadas com plantas',rua='Rua São Salvador',m=[(805.6,-27.7)],ret=1,cor='e3ddd0',ter=[["ripa",1,"5a4a3a"],["ripa",1,"5a4a3a"]],**{'and':[J_(t='varanda',j=16,b=3,pad=[1, 1, 1],par='d6d3ca')]},lat=J_(t='jan',j=16,b=4),viga=['5f8a48',1.2],mur=J_(h=.2,cor='c9c4ba',grade=2.4,gc='4a3f34')),
# Rua Senador Vergueiro (Street View de 2024 a 2026)
 dict(n='SV prédio de faixas lilás',rua='Rua Senador Vergueiro',m=[(1069.8, 667.2)],ret=1,cor='d9d3da',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='d3cbd6',b=8,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV prédio areia de caixilhos',rua='Rua Senador Vergueiro',m=[(1132.5, 709.7)],ret=1,cor='d8cbb0',ter=[['jan',1,20],['porta',.6,'e6e2da'],['jan',1,20],['jan',1,20]],**{'and':[J_(t='corrida',j=16,peit='d8cbb0',b=5,fins=['cbbb9c',.35,5],ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV prédio de pastilha cinza',rua='Rua Senador Vergueiro',m=[(1146.8, 690.0)],cor='c3c6ca',ter=[['loja',1,'d8a62c','2f55a8'],['vao',1],['vao',1]],**{'and':[J_(t='jan',j=16,b=6,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='SV prédio de painéis azuis',rua='Rua Senador Vergueiro',m=[(1173.6, 365.9)],ret=1,cor='ebeae5',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='4f93b0',b=5,fins=['ebeae5',.9,3],ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV igreja de concreto riscado',rua='Rua Senador Vergueiro',m=[(1249.7,395.1)],cor='bdbab2',ter=[['arco',1],['porta',1.2,'6b4a30'],['arco',1]],**{'and':[J_(t='corrida',j=17,peit='bdbab2',b=14,h=.86,fins=['d3d0c8',.35,14])]},lat=J_(t='corrida',j=17,peit='bdbab2',b=12,h=.86,fins=['d3d0c8',.35,12]),topo='plat'),
 dict(n='SV prédio creme de balaústres',rua='Rua Senador Vergueiro',m=[(1230.4, 414.0)],ret=1,cor='e8e0ce',ter=[['jan',1,19],['arco',1.2],['arco',1.2],['jan',1,19]],**{'and':[J_(t='varanda',b=4,pad=[1,1,1,1],par='f3eddf',j=18,cor='e9e5da')]},lat=J_(t='jan',j=16,b=4),topo='balaustre',mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV prédio bege listrado',rua='Rua Senador Vergueiro',m=[(1209.1, 253.5)],ret=1,cor='d3c9ae',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='d3c9ae',b=5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV palacete rosado em U',rua='Rua Senador Vergueiro',m=[(1220.5, 242.0)],ret=1,cor='dcc3ae',ter=[['jan',1,20],['vao',1.4],['jan',1,20]],**{'and':[J_(t='jan',j=16,b=6,w=.48,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV prédio creme de janelas salientes',rua='Rua Senador Vergueiro',m=[(1226.6, 226.7)],ret=1,cor='dfd8c6',ter=[['vao',1]]*4,**{'and':[J_(t='varanda',b=4,pad=[1,0,1,0],par='dfd8c6',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV prédio de sacadas redondas',rua='Rua Senador Vergueiro',m=[(1306.7, 249.6)],ret=1,cor='ddd6c6',ter=[['jan',1,20]]*3,**{'and':[J_(t='varanda',b=3,pad=[1,1,0],par='ddd6c6',j=18)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV torre de vidro sobre o mercado',rua='Rua Senador Vergueiro',m=[(1294.8, 269.8)],ret=1,cor='d9d6cc',ter=[['garagem',1,'e9e7e1'],['loja',1.2,'c2282c','c2282c'],['loja',1.2,'c2282c','c2282c'],['liso2',.6,'d9d6cc']],**{'and':[J_(ate=1,t='corrida',j=17,peit='c9b89c',b=6),J_(t='varanda',b=3,pad=[1,1,1],par='a9c3c6',j=17)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='SV prédio areia de lojas laranja',rua='Rua Senador Vergueiro',m=[(1274.0, 297.8)],ret=1,cor='cbbfa6',ter=[['loja',1,'e0702c','3a332c'],['loja',1,'e0702c','3a332c'],['porta',.5,'3a332c']],**{'and':[J_(t='corrida',j=16,peit='cbbfa6',b=6,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='SV prédio da torre redonda',rua='Rua Senador Vergueiro',m=[(1147.9, -46.3), (1147.4, -46.8)],ret=1,cor='e6dfcc',ter=[['vao',1],['jan',1,18,'e9e5da'],['jan',1,18,'e9e5da']],**{'and':[J_(t='jan',j=18,cor='e9e5da',b=4,w=.55)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='SV prédio areia de linhas finas',rua='Rua Senador Vergueiro',m=[(1167.5, -14.8)],ret=1,cor='d3c6a8',ter=[['loja',1,'2b2d30','2b2d30']]*4,**{'and':[J_(t='jan',j=16,b=6,w=.6,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['e3d9c0',.5]),
# Praia do Flamengo e Rua Dois de Dezembro (Street View de março de 2026)
 dict(n='PF prédio antigo de pedra escura',rua='Praia do Flamengo',m=[(1449.8, -884.8)],ret=1,cor='8d8268',ter=[['arco',1]]*5,**{'and':[J_(t='jan',j=19,cor='6a604c',b=6,w=.42,h=.6,mold='a89c80')]},lat=J_(t='jan',j=16,b=4),topo='balaustre',viga=['a89c80',.5]),
 dict(n='PF prédio bege de sacadas envidraçadas',rua='Praia do Flamengo',m=[(1447.1, -903.4)],ret=1,cor='d9cdb8',ter=[['jan',1,16],['porta',.8,'3a332c'],['jan',1,16]],**{'and':[J_(t='varanda',b=4,pad=[1,0,0,1],par='d9cdb8',j=17,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio de escritórios em grade',rua='Praia do Flamengo',m=[(1453.9, -923.3)],cor='b9bdbf',ter=[['vidro',1]]*5,**{'and':[J_(t='corrida',j=17,peit='8f979c',b=9,fins=['d3d6d6',.4,9])]},lat=J_(t='jan',j=16,b=4),viga=['d9dadb',.8]),
 dict(n='PF prédio branco listrado',rua='Praia do Flamengo',m=[(1404.7, -714.0)],ret=1,cor='eceae5',ter=[['loja',1,'3a3d42','3a3d42'],['porta',.6,'3a3d42']],**{'and':[J_(t='corrida',j=16,peit='eceae5',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF palácio branco de apartamentos',rua='Praia do Flamengo',m=[(1410.9,-739.2)],ret=1,cor='eff0f2',ter=[['jan',1,19,'8a94a0'],['jan',1,19,'8a94a0'],['porta',1,'3a3d42'],['jan',1,19,'8a94a0'],['jan',1,19,'8a94a0']],viga=['ffffff',.6],molde='ffffff',**{'and':[J_(ate=1,t='arco',j=19,cor='8a94a0',b=7,w=.4,h=.6,mold='ffffff'),J_(t='jan',j=19,cor='8a94a0',b=7,w=.42,h=.6,mold='ffffff')]},lat=J_(t='jan',j=19,cor='8a94a0',b=6,w=.4,h=.55,mold='ffffff'),topo='mansarda'),
 dict(n='PF prédio lilás da esquina',rua='Praia do Flamengo',m=[(1415.5, -781.5)],cor='aaa4bd',ter=[['vao',1]]*5,**{'and':[J_(t='corrida',j=16,peit='d9d2bc',b=7,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio creme de varandas largas',rua='Praia do Flamengo',m=[(1360.5, -498.4)],ret=1,cor='dfd6c2',ter=[['loja',1,'3a332c','3a332c']]*3,**{'and':[J_(t='varanda',b=4,pad=[1,1,1,1],par='dfd6c2',j=17)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF castelinho de torre pontuda',rua='Praia do Flamengo',l=4,m=[(1362.6,-513.6),(1365.9,-513.2)],ret=1,cone=1,cor='b08a5e',base2=['8a6a4a',1.6],ter=[['arco',1],['porta',.8,'5a3a28'],['arco',1]],viga=['7a5a3e',.5],molde='d9bd8c',**{'and':[J_(t='arco',j=19,cor='5a3a28',b=3,w=.5,h=.6,mold='d9bd8c')]},lat=J_(t='arco',j=19,cor='5a3a28',b=4,w=.42,h=.55,mold='d9bd8c'),topo='ameias'),
 dict(n='PF torre preta de vidro',rua='Praia do Flamengo',m=[(1345.4, -554.1)],ret=1,cor='33373c',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=17,peit='33373c',b=9,fins=['555b60',.2,9])]},lat=J_(t='liso',cor='d9d6ce'),viga=['e3e0d8',1.4]),
 dict(n='PF prédio branco atrás da figueira',rua='Praia do Flamengo',m=[(1360.9, -572.1)],ret=1,cor='e6e4dc',ter=[['loja',1,'3a3d42','3a3d42']]*3,**{'and':[J_(t='jan',j=16,b=5,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio creme de caixas de vidro',rua='Praia do Flamengo',m=[(1352.5, -315.9)],ret=1,cor='e0d8c4',ter=[['jan',1,19],['jan',1,19],['porta',.9,'3a332c'],['jan',1,19],['jan',1,19]],**{'and':[J_(t='jan',j=16,b=7,w=.55,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['efe9d9',.5],molde='efe9d9'),
 dict(n='PF prédio creme de sacadas redondas',rua='Praia do Flamengo',m=[(1344.0, -362.3), (1342.1, -362.1)],ret=1,cor='e3dac2',ter=[['arco',1]]*5,**{'and':[J_(t='varanda',b=6,pad=[1,0,0,0,0,1],par='e3dac2',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['cfc4a8',.5]),
 dict(n='PF prédio branco de vidros verdes',rua='Praia do Flamengo',m=[(1339.8, -101.6)],ret=1,cor='eceae4',ter=[['vidro',1]]*4,**{'and':[J_(t='corrida',j=17,peit='5a8a72',b=5,fins=['f2f0ea',1,1])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio redondo de faixas',rua='Praia do Flamengo',m=[(1327.3, -163.9)],cor='dfe0dd',ter=[['vidro',1],['vao',1]]*2,**{'and':[J_(t='corrida',j=16,peit='dfe0dd',b=9)]},lat=J_(t='corrida',j=16,peit='dfe0dd',b=5)),
 dict(n='PF prédio branco de janelas em coluna',rua='Praia do Flamengo',m=[(1349.8, 21.2)],ret=1,cor='e6e4dd',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='e6e4dd',b=4,fins=['f4f2ec',.8,2])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio bege de vidraça escura',rua='Praia do Flamengo',m=[(1375.8, 245.1)],ret=1,cor='c9b698',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=17,peit='c9b698',b=6,fins=['c9b698',.7,3])]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio branco de guarda-corpo',rua='Praia do Flamengo',m=[(1387.2, 228.9)],ret=1,cor='e6e7e6',ter=[['garagem',1.2,'3a3d42'],['porta',.7,'3a3d42']],**{'and':[J_(t='varanda',b=2,pad=[1,1],par='d3d6d6',j=17)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio branco de guarda-corpo, ala norte',rua='Praia do Flamengo',m=[(1377.2, 211.6)],ret=1,cor='e6e7e6',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='d3d6d6',j=17)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='PF prédio branco de vidro verde-claro',rua='Praia do Flamengo',m=[(1387.4, 196.7)],ret=1,cor='eceeea',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='eceeea',b=5)]},lat=J_(t='jan',j=16,b=4),viga=['8fb8a6',.6]),
 dict(n='PF prédio de concreto e azul',rua='Praia do Flamengo',m=[(1416.6, 440.6)],ret=1,cor='b9b0a2',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=17,peit='4a6a9c',b=6,fins=['c9c0b2',.6,6])]},lat=J_(t='jan',j=16,b=4),viga=['4a6a9c',.9]),
 dict(n='PF prédio déco creme de curvas',rua='Praia do Flamengo',m=[(1417.2, 425.8)],ret=1,cor='ddceae',ter=[['loja',1,'5a3a34','5a3a34'],['porta',.8,'5a3a34'],['loja',1,'5a3a34','5a3a34']],**{'and':[J_(t='varanda',b=3,pad=[1,0,1],par='ddceae',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),emb='7a4a40',sobe=.6),
 dict(n='DD prédio de sacadas rosadas',rua='Rua Dois de Dezembro',m=[(886.3, -659.8)],ret=1,cor='e6dfe2',ter=[['vao',1]]*2,**{'and':[J_(t='varanda',b=2,pad=[1,1],par='d9b3c4',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD predinho creme de muro amarelo',rua='Rua Dois de Dezembro',l=3,m=[(892.0,-642.7)],ret=1,cor='d9d0b4',ter=[['jan',1,20]]*3,**{'and':[J_(t='jan',j=16,b=3,w=.6)]},lat=J_(t='jan',j=16,b=3),topo='plat',mur=J_(h=1.3,cor='e6cf94',grade=2.6,gc='3a3a3a')),
 dict(n='DD prédio de sacadas cinza-verde',rua='Rua Dois de Dezembro',m=[(885.4, -590.2)],ret=1,cor='e3e2dd',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=3,pad=[1,1,0],par='a9b3ac',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio branco liso',rua='Rua Dois de Dezembro',m=[(870.4, -577.6)],ret=1,cor='edece8',ter=[['jan',1,16],['porta',.7,'3a3d42'],['jan',1,16]],**{'and':[J_(t='jan',j=16,b=5,w=.6,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD predinho areia de toldos',rua='Rua Dois de Dezembro',m=[(864.2, -597.4)],ret=1,cor='d6ccb8',ter=[['jan',1,20],['porta',.7,'3a332c'],['jan',1,20]],**{'and':[J_(t='jan',j=16,b=4,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio cinza de peitoris',rua='Rua Dois de Dezembro',m=[(1118.2, -589.7)],ret=1,cor='d3cec6',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='8f959c',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio azul-celeste',rua='Rua Dois de Dezembro',m=[(1133.5, -586.6)],ret=1,cor='a3bfe0',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='a3bfe0',b=4,ac=1)]},lat=J_(t='jan',j=16,b=4),viga=['8fb0d6',.7],mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio dos brises verdes',rua='Rua Dois de Dezembro',l=3,m=[(1116.2,-541.8)],ret=1,cor='c9cccc',ter=[['vidro',1],['vidro',1],['vao',1]],viga=['b3b6b8',.8],**{'and':[J_(ate=1,t='corrida',j=17,peit='3f7a56',b=20,fins=['c3c6c8',.35,20]),J_(t='corrida',j=17,peit='b9bcbe',b=20,fins=['c3c6c8',.35,20])]},lat=J_(t='liso'),topo='plat'),
 dict(n='DD prédio de pastilha azulada',rua='Rua Dois de Dezembro',m=[(1230.2, -573.6)],ret=1,cor='b3b9c4',ter=[['vao',1]]*4,**{'and':[J_(t='jan',j=16,b=4,w=.45,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio argila',rua='Rua Dois de Dezembro',m=[(1248.1, -571.8)],ret=1,cor='c79f7c',ter=[['ripa',1,'4a7a4a'],['ripa',1,'4a7a4a'],['porta',.6,'4a7a4a']],**{'and':[J_(t='jan',j=16,b=4,w=.45,ac=1)]},lat=J_(t='jan',j=16,b=4)),
 dict(n='DD prédio branco do jardim',rua='Rua Dois de Dezembro',m=[(1234.3, -508.3)],ret=1,cor='e3e2df',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=.5,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD prédio branco do jardim, ao lado',rua='Rua Dois de Dezembro',m=[(1249.6, -508.3)],ret=1,cor='e0dfdc',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='e0dfdc',j=16)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='3a3a3a')),
 dict(n='DD casarão antigo dos arcos',rua='Rua Dois de Dezembro',l=3,m=[(1187.1,-535.7)],cor='d9ceb6',base2=['b3a88f',1.6],ter=[['arco',1]]*6,viga=['efe6d0',.5],molde='efe6d0',**{'and':[J_(t='arco',j=19,cor='7a6a52',w=.42,h=.55,mold='efe6d0')]},lat=J_(t='arco',j=19,cor='7a6a52',w=.4,h=.5,mold='efe6d0'),topo='balaustre'),
# Rua Cosme Velho (Street View de 2010 a 2026)
 dict(n='CV prédio branco do bosque',rua='Rua Cosme Velho',m=[(-1098.7,544.2)],cor='eae9e4',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='eae9e4',b=5,ac=1)]},lat=J_(t='jan',j=16,b=5),mur=J_(h=1.6,cor='b0605a',grade=2.6,gc='3a3a3a')),
 dict(n='CV palacete branco ornado',rua='Rua Cosme Velho',l=2,m=[(-1121.6,566.3)],ret=1,cor='e9e7e0',ter=[['arco',1]]*4,viga=['f8f8f4',.5],**{'and':[J_(t='jan',j=19,cor='8a8a84',b=5,w=.42,h=.55,mold='ffffff')]},lat=J_(t='jan',j=19,cor='8a8a84',b=5,w=.4,h=.55,mold='ffffff'),topo='balaustre'),
 dict(n='CV prédio marrom de arcos',rua='Rua Cosme Velho',m=[(-1130.4,625.2)],ret=1,cor='a58a76',ter=[['arco',1]]*4,**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='8a6a58',j=17,cor='cfc4b4')]},lat=J_(t='liso',cor='d9d4ca')),
 dict(n='CV casa de tijolo de três bicos',rua='Rua Cosme Velho',l=3,m=[(-1144.0,639.4)],ret=1,cor='c4694a',ter=[['vidro',1],['vidro',1],['vidro',1]],viga=['f2efe8',.4],**{'and':[J_(t='corrida',j=17,peit='c4694a',b=6,fins=['f2efe8',.3,6])]},lat=J_(t='jan',j=17,b=3),topo='telha'),
 dict(n='CV escola de cobogó vermelho',rua='Rua Cosme Velho',l=2,m=[(-1153.4,652.2)],ret=1,cor='b9a88e',ter=[['vao',1.4],['liso',1.6]],viga=['9a4a3c',1.2],**{'and':[J_(t='corrida',j=17,peit='9a4a3c',b=6,fins=['d9d0c0',.3,6])]},lat=J_(t='jan',j=17,b=3),topo='plat'),
 dict(n='CV casa creme de colunas',rua='Rua Cosme Velho',l=2,m=[(-1302.9,758.9)],ret=1,cor='ece2c4',ter=[['jan',1,19,'8a7a62'],['porta',.9,'6b4a30'],['jan',1,19,'8a7a62']],viga=['f8f4e6',.4],**{'and':[J_(t='jan',j=19,cor='8a7a62',b=4,w=.42,h=.55,mold='f8f4e6')]},lat=J_(t='jan',j=19,cor='8a7a62',b=4,w=.4,h=.5),topo='balaustre',mur=J_(h=1.2,cor='8f8a80',base='pedra',grade=2.6,gc='2f6a62')),
 dict(n='CV prédio baixo de concreto',rua='Rua Cosme Velho',l=2,m=[(-1286.1,749.0)],ret=1,cor='c3baa6',ter=[['vao',1]]*4,viga=['d3cab6',1.1],**{'and':[J_(t='corrida',j=17,peit='c3baa6',b=6)]},lat=J_(t='jan',j=17,b=3),topo='plat',mur=J_(h=.5,cor='b0a894',grade=2.2,gc='4a4a48')),
 dict(n='CV torre branca de janelas em grade',rua='Rua Cosme Velho',m=[(-1230.8,792.7)],cor='e9e6d8',ter=[['vao',1]]*5,**{'and':[J_(t='corrida',j=16,peit='e9e6d8',b=8,fins=['f6f4ea',.4,8],ac=1)]},lat=J_(t='jan',j=16,b=5),mur=J_(h=2.6,cor='5a7a48',seg=[['m',3],['gar',1.4,'3a3a3a'],['m',.4]])),
 dict(n='CV casarão antigo cinza-azulado',rua='Rua Cosme Velho',l=2,m=[(-1264.0,813.3)],ret=1,cor='bcc6cc',ter=[['jan',1,19,'7a7a76']]*4,viga=['e6e8e8',.4],**{'and':[J_(t='jan',j=19,cor='7a7a76',b=5,w=.4,h=.55,mold='e6e8e8')]},lat=J_(t='jan',j=19,cor='7a7a76',b=5,w=.38,h=.5,mold='e6e8e8'),topo='balaustre'),
 dict(n='CV casa branca dos três arcos',rua='Rua Cosme Velho',l=1,m=[(-1594.6,782.2)],ret=1,cor='f3f3f1',emb='e2e2de',sobe=1,ter=[['arco',1],['arco',1],['arco',1]],molde='ffffff',**{'and':[]},lat=J_(t='jan',j=19,cor='c9a878',b=5,w=.4,h=.55,mold='ffffff'),topo='balaustre'),
# Rua Conde de Baependi e fim da São Salvador (Street View de maio de 2024)
 dict(n='BP prédio de faixas verdes',rua='Rua Conde de Baependi',m=[(487.4,-133.5)],cor='e6e2d8',ter=[['vao',1]]*5,**{'and':[J_(t='corrida',j=16,peit='2f9a6c',b=8,fins=['e6e2d8',.8,4],ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.4,cor='c9c4ba',grade=2.4,gc='4a3a30')),
 dict(n='BP prédio branco de treliças',rua='Rua Conde de Baependi',m=[(523.1,-143.0)],cor='e3e1db',ter=[['vao',1]]*4,**{'and':[J_(t='varanda',b=5,pad=[0,1,0,1,0],par='d9bf86',j=17,cor='e3e1db')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.4,cor='c9c4ba',grade=2.4,gc='4a3a30')),
 dict(n='BP predinho de pastilha cinza',rua='Rua Conde de Baependi',l=3,m=[(531.7,-85.0)],ret=1,cor='b9c0be',ter=[['vao',1.4],['jan',1,20],['porta',.6,'3a3d42']],**{'and':[J_(t='varanda',b=2,pad=[1,0],par='b9c0be',j=20)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.3,cor='c9c4ba',grade=2.6,gc='4a6a5a')),
 dict(n='BP prédio branco da garagem marrom',rua='Rua Conde de Baependi',m=[(517.7,-85.7)],ret=1,cor='eceae5',ter=[['garagem',1.6,'8a7458'],['porta',.6,'3a3d42']],**{'and':[J_(t='jan',j=16,b=3,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=3,w=.4)),
 dict(n='BP prédio azul-claro',rua='Rua Conde de Baependi',m=[(505.3,-80.4)],ret=1,cor='b3c8de',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=.52,bico=1,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='BP prédio areia de sacadinhas',rua='Rua Conde de Baependi',m=[(547.8,-91.5)],ret=1,cor='d6bf9e',ter=[['jan',1,20],['porta',.7,'3a5a4a'],['jan',1,20]],viga=['f0ebdf',.4],**{'and':[J_(t='jan',j=16,b=4,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='BP predinho creme de sacadas curvas',rua='Rua Conde de Baependi',l=3,m=[(648.4,-124.3)],ret=1,cor='dcd3bf',ter=[['jan',1,20],['jan',1,20],['porta',.7,'4a4038'],['jan',1,20]],**{'and':[J_(t='varanda',b=4,pad=[1,0,1,0],par='dcd3bf',j=18,cor='e9e5da')]},lat=J_(t='jan',j=16,b=3),topo='telha',mur=J_(h=.3,cor='c9c4ba',grade=2.6,gc='3f5a4a')),
 dict(n='BP predinho déco creme',rua='Rua Conde de Baependi',l=3,m=[(758.7,-148.4)],ret=1,cor='e3d9c4',ter=[['jan',1,20,'7a4a32'],['jan',1,20,'7a4a32'],['jan',1,20,'7a4a32'],['porta',.9,'7a4a32']],molde='f0e9d9',**{'and':[J_(t='corrida',j=17,peit='e3d9c4',b=3,fins=['efe8d8',.5,1],ac=1)]},lat=J_(t='jan',j=16,b=3),topo='plat'),
 dict(n='BP predinho rosa e verde',rua='Rua Conde de Baependi',m=[(751.3,-140.9)],ret=1,cor='d8d2c6',emb='c98a80',sobe=2.2,ter=[['jan',1,20],['porta',.7,'3a5a4a']],viga=['7fae9a',.6],**{'and':[J_(t='varanda',b=2,pad=[1,1],par='7fae9a',j=16,cor='d8d2c6')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='BP prédio bege de recuo',rua='Rua Conde de Baependi',m=[(721.9,-175.0)],ret=1,cor='d9d3c6',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='d9d3c6',b=6,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.4,cor='c9c4ba',grade=2.4,gc='4a4a48')),
 dict(n='SS prédio amarelo de barra castanha',rua='Rua São Salvador',l=4,m=[(892.3,-59.4)],ret=1,cor='ecd68c',emb='8a5a42',sobe=2.6,ter=[['jan',1,20]]*4,**{'and':[J_(t='jan',j=16,b=5,w=.5)]},lat=J_(t='jan',j=16,b=5,w=.5),topo='telha'),
 dict(n='SS prédio branco de pilotis azul',rua='Rua São Salvador',m=[(901.6,-106.3)],cor='eceae4',ter=[['vao',1]]*5,**{'and':[J_(t='corrida',j=16,peit='eceae4',b=7,ac=1)]},lat=J_(t='jan',j=16,b=5),mur=J_(h=.4,cor='c9c4ba',grade=2.4,gc='2f55a8')),
 dict(n='SS prédio branco das palmeiras',rua='Rua São Salvador',m=[(857.9,-93.0)],ret=1,cor='ebe9e2',ter=[['jan',1,16]]*3,**{'and':[J_(t='varanda',b=3,pad=[0,0,1],par='f2f0ea',j=16,ac=1)]},lat=J_(t='jan',j=16,b=5),mur=J_(h=.5,cor='c9c4ba',grade=2.4,gc='4a6a5a')),
# Rua Ipiranga, Gago Coutinho e Marquês de Abrantes (Street View de 2019 a 2026)
 dict(n='IP galpão antigo das portas verdes',rua='Rua Ipiranga',l=1,m=[(325.7,-174.0)],cor='d8c98c',ter=[['loja',1,'3f6a4a','3f6a4a'],['porta',.7,'3f6a4a'],['loja',1,'3f6a4a','3f6a4a']],**{'and':[]},lat=J_(t='liso'),topo='telha'),
 dict(n='IP sobrado creme de toldos',rua='Rua Ipiranga',l=2,m=[(338.3,-159.3)],ret=1,cor='ddd3b8',ter=[['porta',.8,'8a4a3a'],['loja',1,'8a8a86','8a8a86'],['loja',1,'8a8a86','8a8a86']],**{'and':[J_(t='jan',j=19,cor='8a4a3a',b=3,w=.45,h=.5,mold='c9bd9c')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='IP prédio cinza alto',rua='Rua Ipiranga',m=[(351.1,-155.2)],ret=1,cor='cfcac0',ter=[['jan',1,16],['porta',.7,'3a3d42'],['jan',1,16]],**{'and':[J_(t='jan',j=16,b=4,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='IP prédio azul arredondado',rua='Rua Ipiranga',m=[(434.6,-58.3)],cor='4f82bc',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='4f82bc',b=5,fins=['e6e4de',1,1],ac=1)]},lat=J_(t='corrida',j=16,peit='4f82bc',b=4),mur=J_(h=.6,cor='c9c4ba',grade=2.8,gc='2f4a8c')),
 dict(n='IP predinho da comida',rua='Rua Ipiranga',l=2,m=[(445.3,-50.2)],ret=1,cor='b9b9b6',ter=[['loja',1,'b8322c','f0f0ea'],['loja',1,'b8322c','f0f0ea']],**{'and':[J_(t='jan',j=16,b=2,w=.5)]},lat=J_(t='liso'),topo='plat'),
 dict(n='IP sobrado azul-claro de sacada',rua='Rua Ipiranga',l=3,m=[(451.1,-45.3)],ret=1,cor='b7cfe2',ter=[['porta',.8,'d8a62c'],['jan',1,19,'f3f3ee']],viga=['f6f6f0',.4],**{'and':[J_(t='jan',j=19,cor='f3f3ee',b=2,w=.45,h=.55,mold='f6f6f0')]},lat=J_(t='liso',cor='f0f0ec'),topo='cornija'),
 dict(n='IP sobrado dos cinco arcos',rua='Rua Ipiranga',l=2,m=[(412.8,-27.5)],ret=1,cor='e6d58e',ter=[['arco',1]]*5,viga=['f6f0dc',.4],molde='f6f0dc',**{'and':[J_(t='arco',j=19,cor='8a3a2c',b=5,w=.52,h=.6,mold='f6f0dc')]},lat=J_(t='jan',j=19,cor='8a3a2c',b=3,w=.4,h=.5),topo='balaustre'),
 dict(n='IP prédio branco de varandas e tijolo',rua='Rua Ipiranga',m=[(397.4,-37.1),(397.5,-36.2)],ret=1,cor='e9e7e1',ter=[['garagem',1.2,'3a332c'],['liso2',.6,'a8603f'],['garagem',1,'3a332c']],viga=['f2f0ea',.7],**{'and':[J_(t='varanda',b=3,pad=[0,1,1],par='f2f0ea',j=17,cor='b9c4cc')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='IP sobrado amarelo de persiana',rua='Rua Ipiranga',l=2,m=[(489.5,15.1)],ret=1,cor='ead9a0',ter=[['garagem',1.2,'4a4038'],['porta',.7,'e9e5da']],viga=['f3ecd6',.35],**{'and':[J_(t='jan',j=19,cor='8a8a84',b=3,w=.45,h=.55,mold='f3ecd6')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='IP sobrado branco geminado',rua='Rua Ipiranga',l=2,m=[(500.4,21.4)],ret=1,cor='eeece8',ter=[['porta',.7,'d9d4c8'],['garagem',1.3,'3a3d42'],['loja',1.3,'a83a2c','e9e5da'],['porta',.7,'d9d4c8']],viga=['c9c2b4',.35],**{'and':[J_(t='jan',j=19,cor='e6d79a',b=4,w=.42,h=.55,mold='c9c2b4')]},lat=J_(t='liso'),topo='telha'),
 dict(n='IP predinho areia de sacadas',rua='Rua Ipiranga',l=3,m=[(507.9,27.7)],ret=1,cor='ddd0bd',ter=[['jan',1,18,'c9b56a'],['porta',.8,'c9b56a']],**{'and':[J_(t='varanda',b=2,pad=[1,0],par='ddd0bd',j=18,cor='c9b56a')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='IP prédio lilás do jardim',rua='Rua Ipiranga',m=[(563.3,65.0)],cor='e4e0e2',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='e4e0e2',b=6,fins=['b08fae',.9,2],ac=1)]},lat=J_(t='jan',j=16,b=5),mur=J_(h=1.3,cor='6a3a34',grade=2.6,gc='e6e2da')),
 dict(n='IP prédio branco da ponta',rua='Rua Ipiranga',m=[(530.4,133.4)],ret=1,cor='e6e4df',ter=[['vao',1]]*3,**{'and':[J_(t='jan',j=16,b=4,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.5,cor='c9c4ba',grade=2.6,gc='3a3a3a')),
 dict(n='IP predinho creme de vidraças',rua='Rua Ipiranga',m=[(519.2,124.9)],ret=1,cor='ddd3b6',ter=[['jan',1,20],['jan',1.4,20],['porta',.7,'4a4038']],**{'and':[J_(t='varanda',b=3,pad=[0,1,0],par='ddd3b6',j=17,cor='8fa8c0')]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.6,cor='9a5a48',grade=2.4,gc='e6e2da')),
 dict(n='IP predinho vermelho geométrico',rua='Rua Ipiranga',l=3,m=[(517.8,110.9)],ret=1,cor='a8523f',ter=[['porta',.8,'e9e5da'],['jan',1,20]],**{'and':[J_(t='jan',j=18,cor='efeae0',b=3,w=.45,h=.5)]},lat=J_(t='jan',j=16,b=3),topo='plat',mur=J_(h=.6,cor='a8523f',grade=2.4,gc='d9d4c8')),
 dict(n='GC prédio de pastilha e tijolo',rua='Rua Gago Coutinho',m=[(620.4,-368.0)],ret=1,cor='c4b69c',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='c4b69c',b=5,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.5,cor='c9c4ba',grade=2.8,gc='a83a2c')),
 dict(n='GC prédio branco de frisos vermelhos',rua='Rua Gago Coutinho',m=[(606.8,-360.7)],ret=1,cor='e6e2d9',ter=[['vao',1]]*4,**{'and':[J_(t='corrida',j=16,peit='e6e2d9',b=5,fins=['8f3a34',.3,4],ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.5,cor='c9c4ba',grade=2.8,gc='a83a2c')),
 dict(n='GC prédio castanho da esquina',rua='Rua Gago Coutinho',m=[(604.5,-410.4)],ret=1,cor='bda68c',emb='7a6650',sobe=.4,ter=[['jan',1,20],['porta',.6,'2b2d30'],['jan',1,20]],**{'and':[J_(t='jan',j=16,b=3,w=.4,ac=1)]},lat=J_(t='jan',j=16,b=3,w=.35)),
 dict(n='GC prédio rosado de recuo',rua='Rua Gago Coutinho',m=[(589.8,-407.2)],ret=1,cor='dcc6c6',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='dcc6c6',b=4,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=.5,cor='8a7a6a',grade=2.8,gc='4a3a30')),
 dict(n='GC prédio claro de janelas pequenas',rua='Rua Gago Coutinho',m=[(657.0,-458.4)],cor='dedbd6',ter=[['jan',1,16]]*4,**{'and':[J_(t='jan',j=16,w=.42,ac=1)]},lat=J_(t='jan',j=16,w=.4)),
 dict(n='GC hotel de painéis cinza',rua='Rua Gago Coutinho',l=4,m=[(670.5,-466.2)],cor='c6cace',ter=[['liso',1],['vidro',1],['vidro',1]],viga=['3a3336',1],**{'and':[J_(t='corrida',j=17,peit='c6cace',b=3,h=.8,fins=['3a3f45',.6,3])]},lat=J_(t='liso'),topo='plat'),
 dict(n='GC sobrado branco das sacadas de ferro',rua='Rua Gago Coutinho',l=3,m=[(690.8,-396.5)],ret=1,cor='e9e9e8',ter=[['arco',1]]*4,viga=['f8f8f4',.45],molde='8f8578',**{'and':[J_(t='jan',j=19,cor='4a3a30',b=4,w=.46,h=.6,mold='f8f8f4')]},lat=J_(t='jan',j=19,cor='4a3a30',b=3,w=.36,h=.5),topo='balaustre'),
 dict(n='MA prédio bege da loja amarela',rua='Rua Marquês de Abrantes',m=[(923.1,601.4),(921.4,600.1)],ret=1,cor='d3cbb8',ter=[['loja',1,'e0a81c','e0a81c'],['loja',1,'e0a81c','e0a81c'],['porta',.5,'3a3d42']],viga=['e0a81c',.8],**{'and':[J_(t='jan',j=16,b=5,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=5)),
 dict(n='MA prédio bege de vidraças',rua='Rua Marquês de Abrantes',m=[(1011.7,503.1)],ret=1,cor='d8d0bf',ter=[['jan',1,20],['porta',.8,'3a332c'],['jan',1,20]],**{'and':[J_(t='corrida',j=16,peit='d8d0bf',b=4,ac=1)]},lat=J_(t='jan',j=16,b=5),mur=J_(h=.5,cor='c9c4ba',grade=2.6,gc='3a3a3a')),
 dict(n='MA prédio branco de sacadas curvas',rua='Rua Marquês de Abrantes',m=[(953.8,488.2)],ret=1,cor='e6e0dc',ter=[['vao',1]]*3,**{'and':[J_(t='varanda',b=4,pad=[1,0,1,0],par='f2eeea',j=16,ac=1)]},lat=J_(t='jan',j=16,b=4),mur=J_(h=.6,cor='c9c4ba',grade=2.6,gc='4a3a30')),
 dict(n='MA prédio cinza da alameda',rua='Rua Marquês de Abrantes',m=[(992.3,375.1)],ret=1,cor='b4b6b8',ter=[['loja',1,'e0a81c','e0a81c'],['loja',1,'3a3d42','3a3d42'],['porta',.5,'e9e5da']],viga=['8a4038',.6],**{'and':[J_(t='corrida',j=16,peit='b4b6b8',b=6,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='IP casa geminada vermelha',rua='Rua Ipiranga',l=2,m=[(463.1,42.5)],ret=1,cor='b8504e',emb='8f8578',sobe=.8,ter=[['porta',.7,'e9e5da'],['jan',1,19,'e9e5da'],['jan',1,19,'e9e5da'],['jan',1,19,'e9e5da'],['porta',.7,'e9e5da']],viga=['efe8da',.4],**{'and':[J_(t='jan',j=19,cor='e9e5da',b=5,w=.42,h=.55,mold='efe8da')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='IP casa geminada amarela',rua='Rua Ipiranga',l=2,m=[(466.4,53.8)],ret=1,cor='d9a63c',emb='8f8578',sobe=.8,ter=[['porta',.7,'e9e5da'],['jan',1,19,'e9e5da'],['jan',1,19,'e9e5da'],['jan',1,19,'e9e5da'],['porta',.7,'e9e5da']],viga=['efe8da',.4],**{'and':[J_(t='jan',j=19,cor='e9e5da',b=5,w=.42,h=.55,mold='efe8da')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='IP casa geminada vermelha de baixo',rua='Rua Ipiranga',l=2,m=[(476.1,62.7)],ret=1,cor='b8504e',emb='8f8578',sobe=.8,ter=[['porta',.7,'e9e5da'],['jan',1,19,'e9e5da'],['jan',1,19,'e9e5da'],['jan',1,19,'e9e5da'],['porta',.7,'e9e5da']],viga=['efe8da',.4],**{'and':[J_(t='jan',j=19,cor='e9e5da',b=5,w=.42,h=.55,mold='efe8da')]},lat=J_(t='liso'),topo='cornija'),
# Rua Alice, da pracinha para cima (Street View de março de 2026)
 dict(n='AL predinho creme do toldo azul',rua=RA,l=4,m=[(-507.3,257.7)],ret=1,cor='ddd6c2',ter=[['porta',.5,'3a3d42'],['loja',1.6,'2450a8','2450a8'],['loja',1.2,'e0b03a','e0b03a']],**{'and':[J_(t='jan',j=16,b=4,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='AL predinho rosado de sacadas',rua=RA,l=3,m=[(-515.6,250.4)],ret=1,cor='ddbfae',ter=[['vao',1],['vao',1.4]],viga=['efe8da',.5],**{'and':[J_(t='varanda',b=2,pad=[0,1],par='efe8da',j=17,cor='c98a68')]},lat=J_(t='jan',j=16,b=2),mur=J_(h=.5,cor='d9d2c4',grade=2.2,gc='3a3a3a')),
 dict(n='AL sobrado cinza do toldo vermelho',rua=RA,l=2,m=[(-492.1,232.7)],ret=1,cor='b9b3a6',ter=[['loja',1,'a82a30','a82a30'],['loja',1.2,'a82a30','a82a30']],viga=['a82a30',.7],**{'and':[J_(t='jan',j=20,b=3,w=.34,h=.5)]},lat=J_(t='liso'),topo='telha'),
 dict(n='AL sobrado cinza do toldo verde',rua=RA,l=2,m=[(-484.3,238.8)],ret=1,cor='a8a496',ter=[['loja',1,'2f6b45','2f6b45'],['loja',1,'2f6b45','2f6b45']],viga=['3a4a40',.7],**{'and':[J_(t='jan',j=18,cor='f0f0ea',b=4,w=.44,h=.5)]},lat=J_(t='liso'),topo='telha'),
 dict(n='AL sobrado amarelo de portas verdes',rua=RA,l=2,m=[(-539.4,229.2)],ret=1,cor='d99a2c',ter=[['ripa',1,'3a4450'],['loja',1.2,'2b2d30','2b2d30'],['loja',1.2,'2b2d30','2b2d30'],['porta',.9,'2f5a3c']],viga=['f2ead8',.35],**{'and':[J_(t='jan',j=19,cor='2f6a44',b=4,w=.45,h=.5,mold='a9a392')]},lat=J_(t='liso'),topo='telha'),
 dict(n='AL casa verde-clara',rua=RA,l=2,m=[(-557.2,230.6)],ret=1,cor='b5cc6a',ter=[['jan',1,20],['jan',1,20],['jan',1,20]],**{'and':[J_(t='jan',j=20,b=3,w=.36,h=.5,mold='a9a392')]},lat=J_(t='jan',j=20,b=2),topo='cornija'),
 dict(n='AL predinho branco de recuo',rua=RA,l=4,m=[(-534.9,198.4)],ret=1,cor='eceae4',ter=[['vao',1],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='eceae4',b=3,fins=['8c98a8',.4,3],ac=1)]},lat=J_(t='jan',j=16,b=2),mur=J_(h=.5,cor='c9c4ba',grade=2.6,gc='3a3a3a')),
 dict(n='AL predinho branco da garagem',rua=RA,l=3,m=[(-526.2,202.9)],ret=1,cor='e9e6de',ter=[['jan',1,16],['jan',1,16]],**{'and':[J_(t='jan',j=16,b=3,w=.5,ac=1)]},lat=J_(t='jan',j=16,b=2),mur=J_(h=2,cor='8f8a80',base='pedra',seg=[['gar',1.4,'6a6d70'],['m',2]])),
 dict(n='AL casa de painéis vermelhos',rua=RA,l=2,m=[(-568.3,229.4)],ret=1,cor='a59f92',ter=[['jan',1,17],['jan',1,17]],**{'and':[J_(t='corrida',j=17,peit='b03a2c',b=4)]},lat=J_(t='jan',j=16,b=2),topo='plat',mur=J_(h=2.6,cor='8f8a80',base='pedra',seg=[['m',3],['por',.7,'d9d4c8'],['m',.4]])),
 dict(n='AL casa antiga cinza',rua=RA,l=1,m=[(-582.4,229.9)],ret=1,cor='a8a294',ter=[['jan',1,20,'6a4a38'],['jan',1,20,'6a4a38'],['porta',.9,'6a4a38'],['jan',1,20,'6a4a38']],**{'and':[]},lat=J_(t='liso'),topo='cornija'),
 dict(n='AL casa branca de janela em arco',rua=RA,l=2,m=[(-565.2,186.1),(-568.9,173.7)],ret=1,cor='f1efe9',ter=[['jan',1,20,'6a4a38'],['jan',1,20,'6a4a38'],['jan',1,20,'6a4a38']],molde='8f8a80',**{'and':[J_(t='arco',j=19,cor='5a4a3c',b=2,w=.4,h=.55,mold='8f8a80')]},lat=J_(t='jan',j=20,b=2),topo='beiral'),
 dict(n='AL sobrado verde de sacada',rua=RA,l=2,m=[(-597.4,211.7),(-604.3,211.1)],ret=1,cor='5f8a4a',ter=[['jan',1,20,'5a3a2c'],['jan',1,20,'5a3a2c'],['porta',.8,'5a3a2c']],molde='e9e5d6',**{'and':[J_(t='jan',j=19,cor='5a3a2c',b=3,w=.4,h=.55,mold='e9e5d6')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='AL sobrado azul-noite',rua=RA,l=2,m=[(-600.6,156.3)],ret=1,cor='34435a',ter=[['jan',1,20,'2b3548'],['porta',.9,'22293a']],**{'and':[J_(t='jan',j=19,cor='4a5a74',b=3,w=.4,h=.5)]},lat=J_(t='liso'),topo='cornija'),
 dict(n='AL casa pêssego de venezianas',rua=RA,l=2,m=[(-591.2,165.5)],ret=1,cor='f0eadf',base2=['d3a184',2.2],ter=[['jan',1,18,'8a6a48'],['jan',1,18,'8a6a48']],molde='d3a184',**{'and':[J_(t='jan',j=18,cor='8a6a48',b=2,w=.46,h=.5,mold='d3a184')]},lat=J_(t='jan',j=18,cor='8a6a48',b=3,w=.4),topo='cornija'),
# Rua do Catete, do lado do Museu da República (Street View de março de 2026)
 dict(n='RC sobrado marrom de arcos',rua=RC,l=2,m=[(1093.9, -996.1)],ret=1,cor='9a7a62',ter=[['loja',1,'8a3a2c','8a3a2c']]*3,viga=['d9cbb0',.4],**{'and':[J_(t='arco',j=19,cor='6a5442',b=5,w=.5,h=.55,mold='d9cbb0')]},lat=J_(t='jan',j=19,cor='6a5442',b=4,w=.36,h=.5),topo='cornija'),
 dict(n='RC sobrado bege',rua=RC,l=2,m=[(1083.2, -1004.3)],ret=1,cor='cdbfa4',ter=[['loja',1,'e9e5da','4a4038']]*2,viga=['e6dcc4',.4],**{'and':[J_(t='arco',j=19,cor='8a7a62',b=4,w=.5,h=.55,mold='e6dcc4')]},lat=J_(t='jan',j=19,cor='8a7a62',b=4,w=.36,h=.5),topo='telha'),
 dict(n='RC casarão dourado de balaústres',rua=RC,l=2,m=[(1091.0, -1023.2)],ret=1,cor='d8c07a',ter=[['arco',1]]*5,viga=['f3ead0',.4],**{'and':[J_(t='arco',j=19,cor='7a6238',b=5,w=.5,h=.55,mold='f3ead0')]},lat=J_(t='jan',j=19,cor='7a6238',b=4,w=.36,h=.5),topo='balaustre'),
 dict(n='RC casarão creme de cúpula',rua=RC,l=2,m=[(1099.8, -1041.3)],ret=1,cor='e6dcc0',ter=[['arco',1]]*5,viga=['f6f0e0',.4],**{'and':[J_(t='arco',j=19,cor='6a5f50',b=5,w=.5,h=.55,mold='f6f0e0')]},lat=J_(t='jan',j=19,cor='6a5f50',b=4,w=.36,h=.5),topo='balaustre'),
 dict(n='RC sobrado azul de três andares',rua=RC,l=3,m=[(1089.0, -1054.1)],ret=1,cor='9fb4cc',ter=[['arco',1]]*5,viga=['f3f3ee',.4],**{'and':[J_(t='arco',j=19,cor='4a4f58',b=5,w=.5,h=.55,mold='f3f3ee')]},lat=J_(t='jan',j=19,cor='4a4f58',b=4,w=.36,h=.5),topo='balaustre'),
 dict(n='RC sobrado rosa de três andares',rua=RC,l=3,m=[(1099.6, -1064.1)],ret=1,cor='e59ab8',ter=[['arco',1]]*3,viga=['f6eef0',.4],**{'and':[J_(t='arco',j=19,cor='4a4f58',b=3,w=.5,h=.55,mold='f6eef0')]},lat=J_(t='jan',j=19,cor='4a4f58',b=4,w=.36,h=.5),topo='balaustre'),
 dict(n='RC sobrado bege da esquina',rua=RC,l=2,m=[(1097.2, -1070.6)],ret=1,cor='d6c8a8',ter=[['loja',1,'2f6ba8','2f6ba8'],['loja',1,'3a3d42','3a3d42']],viga=['f0e8d2',.4],**{'and':[J_(t='arco',j=19,cor='6a5f50',b=4,w=.5,h=.55,mold='f0e8d2')]},lat=J_(t='jan',j=19,cor='6a5f50',b=4,w=.36,h=.5),topo='cornija'),
 dict(n='RC sobrado da esquina verde-claro',rua=RC,l=2,m=[(1097.2, -1077.1)],ret=1,cor='d5dcc8',ter=[['loja',1,'2b2d30','2b2d30'],['loja',1,'2b2d30','2b2d30']],viga=['f6f3e4',.4],**{'and':[J_(t='arco',j=19,cor='3f6a52',b=4,w=.5,h=.55,mold='f6f3e4')]},lat=J_(t='jan',j=19,cor='3f6a52',b=4,w=.36,h=.5),topo='balaustre'),
 dict(n='RC sobradinho de janelas azuis',rua=RC,l=2,m=[(1102.4, -1099.3)],ret=1,cor='eeece4',ter=[['loja',1,'b8322c','b8322c']],viga=['c9d2dc',.4],**{'and':[J_(t='arco',j=19,cor='2f55a8',b=3,w=.5,h=.55,mold='c9d2dc')]},lat=J_(t='jan',j=19,cor='2f55a8',b=4,w=.36,h=.5),topo='balaustre'),
 dict(n='RC sobrado branco comprido',rua=RC,l=3,m=[(1068.3,-890.7)],cor='ece4cc',ter=[['arco',1]]*4,viga=['d3cab0',.4],**{'and':[J_(t='arco',j=19,cor='5a6a74',w=.36,h=.55,mold='cfc6ae')]},lat=J_(t='arco',j=19,cor='5a6a74',w=.36,h=.55,mold='cfc6ae'),topo='cornija'),
 dict(n='RC sobrado azul-claro de portas',rua=RC,l=2,m=[(1077.6,-903.3)],ret=1,cor='bcd0dc',ter=[['loja',1,'2f55a8','2f55a8'],['loja',1,'2f55a8','2f55a8']],**{'and':[J_(t='jan',j=19,cor='2f4a7a',b=4,w=.42,h=.55,mold='f3f3ee')]},lat=J_(t='liso'),topo='cornija'),
 dict(n='RC hotel de arcos',rua=RC,l=3,m=[(1050.2,-925.0)],cor='ddd2b8',ter=[['arco',1]]*5,viga=['efe8d4',.45],**{'and':[J_(t='jan',j=19,cor='7a6a52',w=.4,h=.55,mold='f3ecd8')]},lat=J_(t='jan',j=19,cor='7a6a52',w=.36,h=.5,mold='f3ecd8'),topo='balaustre'),
 dict(n='RC prédio da faixa roxa',rua=RC,m=[(1030.5,-684.1)],ret=1,cor='d9d4cc',ter=[['loja',1,'2f6ba8','2f6ba8'],['loja',1,'3a3d42','3a3d42'],['loja',1,'2f55a8','2f55a8']],viga=['8f8a86',1],**{'and':[J_(t='corrida',j=16,peit='d9d4cc',b=5,fins=['a05a86',.9,1],ac=1)]},lat=J_(t='liso')),
 dict(n='RC prédio creme arredondado',rua=RC,m=[(1023.2,-731.3)],cor='e3dac4',ter=[['loja',1,'e08a1c','e08a1c']]*5,viga=['e08a1c',.8],**{'and':[J_(t='jan',j=16,w=.46,ac=1)]},lat=J_(t='jan',j=16,w=.42,ac=1)),
 dict(n='INES palácio amarelo',cupula=1,engole=(-177.6,-39.3),rua=RL,l=4,al=215,m=[(-162.4,-20.6)],cor='e4c566',corP='f6f0dc',emb='c9bd9f',sobe=1.4,base2=['f0e6c8',4.4],ter=[['arco',1]]*7,viga=['f8f2de',.7],molde='f8f2de',**{'and':[J_(ate=1,t='arco',j=19,cor='8a7a5a',w=.4,h=.7,mold='f8f2de'),J_(t='jan',j=19,cor='8a7a5a',w=.38,h=.66,mold='f8f2de')]},lat=J_(t='jan',j=19,cor='8a7a5a',w=.38,h=.66,mold='f8f2de'),topo='balaustre',mur=J_(h=1.2,cor='a59a84',grade=2.8,gc='3a4038',o=6)),
 dict(n='INES casa amarela',rua=RL,l=2,m=[(-206.4,14.4),(-206.0,13.9)],ret=1,cor='e4c566',ter=[['jan',1,19,'8a7a5a'],['porta',.7,'6b4a30'],['jan',1,19,'8a7a5a']],**{'and':[J_(t='jan',j=19,cor='8a7a5a',b=3,w=.42,h=.68,mold='f8f2de')]},lat=J_(t='jan',j=19,cor='8a7a5a',b=3,w=.42,h=.68,mold='f8f2de'),topo='balaustre'),
# fim da General Glicério: a rodinha e as duas ruas de trás (Street View de 2018 a 2026)
 dict(n='CB prédio das faixas de barro',rua=CB,m=[(-557.0,1092.2),(-555.8,1093.6),(-556.5,1093.7)],ret=1,cor='f2efe6',ter=[['vao',1],['vao',1.3],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='b5623c',b=4,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=4.4,cor='c9b88f',base='pedra',seg=[['gar',1.2,'5a4630'],['m',.25],['gar',2.6,'7a6238'],['m',.25],['por',.9,'5a2f22']])),
 dict(n='CB prédio creme do muro de pedra',rua=CB,m=[(-605.5,1137.8),(-604.9,1139.2)],ret=1,cor='ebe7da',ter=[['vao',1]]*5,**{'and':[J_(t='jan',j=16,b=6,w=.55,ac=1)]},lat=J_(t='jan',j=16,b=5,w=.5,ac=1),mur=J_(h=4.2,cor='cdb88c',base='pedra',seg=[['gar',1.6,'3e342c'],['m',.5],['gar',1.6,'3e342c'],['m',.5],['gar',1.6,'3e342c'],['m',1]])),
 dict(n='CB prédio em L branco e cinza',rua=CB,m=[(-641.8,1149.1),(-642.4,1149.8)],cor='f6f6f4',ter=[['vao',1]]*3,**{'and':[J_(t='corrida',j=16,peit='f6f6f4',b=4,ac=1)]},lat=J_(t='corrida',j=16,peit='f6f6f4',b=4,ac=1),mur=J_(h=4.2,cor='f4f4f2',seg=[['gar',1.5,'5f5240'],['m',.2],['gar',1.5,'5f5240'],['m',.2],['gar',1.5,'5f5240'],['m',.2]])),
 dict(n='CB predinho dos pilares salmão',rua=CB,m=[(-688.5,1139.5),(-689.1,1141.6),(-691.0,1140.8)],ret=1,cor='ddd2c2',ter=[['vao',1,'c4735a'],['vao',1.4,'c4735a'],['vao',1,'c4735a']],**{'and':[J_(t='jan',j=16,b=4,w=.45,ac=1)]},lat=J_(t='jan',j=16,b=3),mur=J_(h=2.7,cor='e3dccd',seg=[['por',.7,'2f7a55'],['m',2.4],['por',.7,'2f7a55'],['m',1.4]])),
 dict(n='OM prédio curvo',rua=OM,m=[(-720.4,1121.4),(-721.9,1114.9)],cor='f4f4f0',ter=[['vao',1],['vao',1]],**{'and':[J_(t='corrida',j=16,peit='f4f4f0',b=4,ac=1)]},lat=J_(t='corrida',j=16,peit='f4f4f0',b=4,ac=1)),
 dict(n='OM casarão branco de janelas azuis',rua=OM,m=[(-743.4,1062.9),(-743.3,1061.0)],ret=1,cor='f3f3f1',ter=[['jan',1,18,'2450a8'],['jan',1,18,'2450a8'],['jan',1,18,'2450a8'],['porta',.7,'2450a8']],**{'and':[J_(t='jan',j=18,cor='2450a8',b=5,w=.5),J_(t='arco',j=18,cor='2450a8',b=5,w=.5),J_(t='jan',j=18,cor='2450a8',b=5,w=.5)]},lat=J_(t='jan',j=18,cor='2450a8',b=4,w=.45),topo='beiral',mur=J_(h=.5,cor='e6e6e2',grade=2.8,gc='2a4c9c',seg=[['m',4],['por',.8,'2a4c9c']])),
 dict(n='OM prédio de azulejo bege',rua=OM,m=[(-746.6,1032.0),(-747.2,1031.9),(-749.5,1033.3)],ret=1,cor='d8c9a6',ter=[['garagem',1.6,'3c322a'],['garagem',1,'3c322a']],emb='7d4a3a',sobe=1,viga=['7d4a3a',.9],**{'and':[J_(ate=1,t='terraco',cor='d8c9a6'),J_(t='corrida',j=16,peit='d8c9a6',b=4,ac=1)]},lat=J_(t='jan',j=16,b=3)),
 dict(n='OM prédio bege de jardineira',rua=OM,m=[(-744.8,960.3)],ret=1,cor='e6dcc6',ter=[['ripa',1.4,'5a4a34'],['ripa',.8,'5a4a34'],['vao',1.6]],viga=['efe8d6',.8],**{'and':[J_(t='varanda',b=3,pad=[1,1,1],par='efe8d6',j=16,cor='e6dcc6')]},lat=J_(t='jan',j=16,b=3)),
 dict(n='OM prédio das faixas de barro',rua='Rua Professor Ortiz Monteiro',m=[(-750.4,996.0),(-748.2,995.6)],ret=1,cor='f1efe9',ter=[['vao',1,'a8453a'],['ripa',1.2,'2f3134'],['vao',1,'a8453a']],viga=['a8453a',1.4],**{'and':[J_(t='varanda',b=4,pad=[1,0,1,0],par='f4f3ee',j=16,peit='a8453a')]},lat=J_(t='jan',j=16,b=5)),
]
FICHAS+=[dict(n='Liceu ginásio',m=[(-557.5,-517.2)],ret=1,cor='f1f0ea',ter=[],lat=dict(t='ginasio'),**{'and':[dict(t='ginasio')]})]
# ---- os três palácios (vistos de fora, em fotos públicas e na vista aérea; detalhes simplificados) ----
FICHAS+=[
 dict(n='Palácio do Catete',rua='Rua do Catete',m=[(1177.3,-1072.0)],l=3,al=135,cor='ddd3cb',emb='a59f95',sobe=1.3,semcal=1,frisos=0,viga=['cfc7be',.9],molde='b5aea4',ter=[],
   lat0=J_(t='arco',b=0,w=.36,h=.62,corP='aca69c',mold='c4beb3'),
   **{'and':[J_(ate=1,t='arco',b=8,w=.4,h=.62,corP='aca69c',mold='c4beb3'),J_(ate=2,t='jan',j=20,b=8,w=.4,h=.6,mold='c2b8ae',fx='cfc6bd'),J_(t='jan',j=20,b=8,w=.4,h=.56,mold='c2b8ae')]},lat=J_(t='jan',j=20,b=0,w=.36,h=.58,mold='c2b8ae'),topo='balaustre',aves=5),
 dict(n='Museu da República anexo e Galeria do Lago',rua='',m=[(1214.0,-1045.2)],l=3,al=112,cor='f1efe7',emb='d9d4c6',sobe=.5,semcal=1,viga=['d8cfba',.3],molde='c9bfa8',ter=[],lat0=J_(t='arco',b=0,w=.3,h=.62,corP='f1efe7',mold='c9bfa8'),
   **{'and':[J_(ate=1,t='arco',b=0,w=.3,h=.62,corP='f1efe7',mold='c9bfa8'),J_(t='jan',j=16,b=0,w=.3,h=.5,mold='c9bfa8')]},lat=J_(t='jan',j=16,b=0,w=.3,h=.5,mold='c9bfa8'),topo='cornija',frente=(1190,-1043)),
 dict(n='Palácio Guanabara',rua='Rua Pinheiro Machado',m=[(253.0,422.4),(252.6,422.7)],l=2,al=105,cor='f3efe3',emb='cfc8b8',sobe=1.1,semcal=1,viga=['ffffff',.6],molde='ded8c8',
   ter=[['fran',1,'f4f1e6']],bay=4.4,**{'and':[J_(t='arco',j=25,cor='fbf8ee',b=0,w=.46,mold='ffffff')]},lat=J_(t='jan',j=19,cor='f4f1e6',b=0,w=.4,h=.64,mold='ffffff'),topo='balaustre',portico=1,frente=(274.5,417.5)),
 dict(n='Palácio Laranjeiras ala oeste',rua='',m=[(309.4,-364.7)],l=2,al=92,cor='e9e2d2',emb='bdb5a5',sobe=1.2,semcal=1,viga=['f6f1e4',.5],molde='d5ccb8',
   ter=[['fran',1,'f4f1e6']],bay=4.6,**{'and':[J_(t='jan',j=19,cor='f1ede2',b=0,w=.42,h=.66,mold='f8f4e8')]},lat=J_(t='jan',j=19,cor='f1ede2',b=0,w=.4,h=.64,mold='f8f4e8'),topo='mansarda'),
 dict(n='Palácio Laranjeiras corpo principal',rua='',m=[(345.8,-343.4)],l=2,al=104,cor='e9e2d2',emb='bdb5a5',sobe=1.2,semcal=1,viga=['f6f1e4',.5],molde='d5ccb8',
   ter=[['fran',1,'f4f1e6']],bay=4.6,**{'and':[J_(t='arco',j=25,cor='f4eedd',b=0,w=.44,mold='f8f4e8')]},lat=J_(t='arco',j=25,cor='f4eedd',b=0,w=.42,mold='f8f4e8'),topo='mansarda'),
]
def aplicar(J,e):
    def und(d):
        x=z=0;o=[]
        for i in range(0,len(d),2): x+=d[i];z+=d[i+1];o.append((x/10,z/10))
        return o
    ruas=[(LineString(und(r[6])),J['nomes'][r[2]] if r[2]>=0 else '') for r in J['ruas'] if r[0] in(0,4)]
    pds=[s for s,n in ruas if n=='Rua Pereira da Silva']
    PAV=[(LineString(und(r[6])),r[1]) for r in J['ruas'] if r[0] in(0,4)]
    P=J['predios']; C=[]
    for b in P:
        q=und(b[2]); C.append(Polygon(q) if len(q)>2 else None)
    fora=set(); novos=[]; fichas=[]; sobras=[]
    for f in FICHAS:
        ids=[i for i,g in enumerate(C) if g is not None and i not in fora and P[i][3]>0 and any(math.hypot(g.centroid.x-m[0],g.centroid.y-m[1])<1.6 for m in f['m'])]
        if not ids: print('ficha sem prédio:',f['n']); continue
        g=unary_union([C[i].buffer(.3) for i in ids]).buffer(-.3)
        if g.geom_type!='Polygon': g=max(g.geoms,key=lambda k:k.area)
        g=Polygon(g.exterior)
        if f.get('ret'):
            r=g.minimum_rotated_rectangle
            g=r if g.area/r.area>.6 else g.buffer(1.5,join_style=2).buffer(-1.5,join_style=2).simplify(1)
        else: g=g.simplify(.8)
        # retângulo que avança sobre o asfalto volta para o contorno medido, já recortado pela rua
        pv=unary_union([l.buffer(w_/2+.6,cap_style=2) for l,w_ in PAV if l.distance(g)<w_])
        if not pv.is_empty and g.intersection(pv).area>2.5:
            g=g.difference(pv); g=max(g.geoms,key=lambda k:k.area) if hasattr(g,'geoms') else g
            g=Polygon(g.exterior).buffer(-.8,join_style=2).buffer(.8,join_style=2); g=max(g.geoms,key=lambda k:k.area) if hasattr(g,'geoms') else g; g=g.simplify(1); print('aparado na rua:',f['n'],round(g.area))
        big=max(ids,key=lambda i:C[i].area); b=P[big]; h=max(P[i][3] for i in ids)
        s=min([q for q,n in ruas if n==f['rua']] if 'rua' in f else pds,key=lambda s:s.distance(g)); pts=list(g.exterior.coords)[:-1]; best=None
        for i in range(len(pts)):
            a,c=pts[i],pts[(i+1)%len(pts)]; L=math.hypot(c[0]-a[0],c[1]-a[1])
            if L<4: continue
            mx,mz=(a[0]+c[0])/2,(a[1]+c[1])/2; q=s.interpolate(s.project(__import__('shapely').geometry.Point(mx,mz))); d=math.hypot(q.x-mx,q.y-mz)
            nx,nz=(c[1]-a[1])/L,-(c[0]-a[0])/L
            if g.contains(__import__('shapely').geometry.Point(mx+nx*.4,mz+nz*.4)): nx,nz=-nx,-nz
            cs=((q.x-mx)*nx+(q.y-mz)*nz)/max(d,.1)
            sc=d-cs*14-min(L,16)*.3
            if best is None or sc<best[0]: best=(sc,mx,mz,d,nx,nz)
        if f['n'].startswith('660'):   # a quina dos fundos, na saída do condomínio, é aparada: o retângulo sobrava sobre a passagem
            v=list(g.exterior.coords)[:-1]; k=min(range(len(v)),key=lambda i:math.hypot(v[i][0]+469.3,v[i][1]+467.6)); p0,p1,p2=v[k-1],v[k],v[(k+1)%len(v)]
            corta=lambda q:(lambda L_,t_:(p1[0]+(q[0]-p1[0])*t_/L_,p1[1]+(q[1]-p1[1])*t_/L_))(math.hypot(q[0]-p1[0],q[1]-p1[1]),11.5 if abs(q[1]-p1[1])<abs(q[0]-p1[0]) else 5)
            v[k:k+1]=[corta(p0),corta(p2)]; g=Polygon(v); pts=v
        if 'frente' in f:   # frente escolhida a dedo
            for q0,q1 in zip(pts,pts[1:]+pts[:1]):
                L=math.hypot(q1[0]-q0[0],q1[1]-q0[1]); mx,mz=(q0[0]+q1[0])/2,(q0[1]+q1[1])/2
                if L<6: continue
                dd=math.hypot(mx-f['frente'][0],mz-f['frente'][1]); nx,nz=(q1[1]-q0[1])/L,-(q1[0]-q0[0])/L
                if g.contains(Point(mx+nx*.4,mz+nz*.4)): nx,nz=-nx,-nz
                if best[0]>-1e5 or dd<best[0]+1e6: best=(dd-1e6,mx,mz,best[3],nx,nz)
            print('frente',f['n'],best)
        if f['n'].startswith('Liceu 740'):   # o muro de pedra termina antes, deixando o recuo do canteiro ao lado do portão
            vq=list(g.exterior.coords)[:-1]; g=Polygon([(q[0]-.9*.9604,q[1]+.9*.2788) if (q[0]+528)*.9572-(q[1]+423.5)*.2895>-2 else q for q in vq]); pts=list(g.exterior.coords)[:-1]; 
        fic={k:v for k,v in f.items() if k not in('m','ret','frente','engole')}; fic['fx']=round(best[1],1); fic['fz']=round(best[2],1); fic['nx'],fic['nz']=round(best[4],4),round(best[5],4); fic['g']=round(max(0,best[3]-8.0),1)
        n=[b[0] if b[0] in(5,6) else 0,max(1,round(h/10/3.05)),e(pts),h,1 if f.get('topo') in('telha','beiral') else 0,b[5],int(f['cor'],16),len(fichas)]
        if f.get('l'): n[1]=f['l']
        if f.get('al'): n[3]=f['al']
        if f.get('topo') in('telha','beiral'): n[0]=5
        novos.append(n); fichas.append(fic); fora|=set(ids)
        if 'engole' in f:   # contorno do terreno que a prefeitura grava como prédio: sobra só o que fica fora do palácio
            for i_,g_ in enumerate(C):
                if g_ is not None and i_ not in fora and math.hypot(g_.centroid.x-f['engole'][0],g_.centroid.y-f['engole'][1])<2:
                    fora.add(i_); r_=g_.difference(g.buffer(1.2)).buffer(-1.5,join_style=2).buffer(1.5,join_style=2)
                    for q_ in getattr(r_,'geoms',[r_]):
                        if q_.area>150: sobras.append([3,2,e(list(Polygon(q_.exterior).simplify(.6).exterior.coords)[:-1]),61,0,P[i_][5],int(f['cor'],16)]); print('anexo',f['n'],round(q_.area),[round(v) for v in q_.bounds])
    # contornos pequenos que sobram dentro dos novos retângulos (casa de máquinas, puxadinhos) saem
    # ---- jardim do Museu da República: caminhos largos de asfalto, os dois lagos ligados pelo rio (mapa do museu) e a saída dos portões ----
    dentro=lambda q:all(1203<x<1513 and -1112<z<-985 for x,z in q)
    for r in J['ruas']:
        if r[0]==1 and dentro(und(r[6])): r[1]=4.6
    for q in([(1392.6,-1096.5),(1391.8,-1112)],[(1509.9,-1084.4),(1530,-1086.5)]): J['ruas'].append([1,4.6,-1,'footway',0,0,e(q)])
    lg=[(i,Polygon(und(l))) for i,l in enumerate(J['lago'])]; pq=[(i,l) for i,l in lg if 1250<l.centroid.x<1500 and -1080<l.centroid.y<-1000]
    if len(pq)==2:
        u_=unary_union([l for _,l in pq]+[LineString([(1382,-1041),(1390,-1040.5),(1399,-1042),(1408,-1045.5),(1418,-1047)]).buffer(3.2)]); u_=Polygon(u_.exterior).simplify(.25)
        J['lago']=[l for i,l in enumerate(J['lago']) if i not in [k for k,_ in pq]]+[e(list(u_.exterior.coords)[:-1])]; print('lago do museu',round(u_.area))
        pal=[LineString([(1246,-1059.5),(1384,-1073)]),LineString([(1400,-1073.5),(1528,-1086)])]
        limpo=[Point(x,z).buffer(rr_) for x,z,rr_ in((1391.5,-1072,10),(1396,-1025,7),(1256,-999,12),(1518,-1106,13),(1204,-1073,11),(1235,-1076,8),(1458,-1007,8),(1270,-1031,4),(1295,-1094.5,4),(1418,-1058,4),(1463,-1092,4),(1490,-1054,4),(1355,-1045,6),(1396,-1042,6),(1439,-1051,6))]
        J['arv']=[a for a in J['arv'] if not(any(l.distance(Point(a[0]/2,a[1]/2))<7.5 for l in pal) or any(l.contains(Point(a[0]/2,a[1]/2)) for l in limpo) or u_.distance(Point(a[0]/2,a[1]/2))<2.5)]
        jd=lambda a:1203<a[0]/2<1532 and -1122<a[1]/2<-988   # no jardim as árvores têm tronco alto e gramado livre embaixo
        nv=[]; k_=0
        for a in J['arv']:
            if jd(a) and a[3]=='m':
                k_+=1
                if k_%5>2 or any(math.hypot(a[0]-b[0],a[1]-b[1])<13 for b in nv if jd(b)): continue
                a=[a[0],a[1],round((1.25+.35*((k_*37)%10)/10)*20),'f' if k_%9==0 else 'g']
            nv.append(a)
        cj=[LineString(und(r[6])) for r in J['ruas'] if r[0]==1 and r[1]==4.6]
        nv=[a for a in nv if not(jd(a) and any(l.distance(Point(a[0]/2,a[1]/2))<4 for l in cj))]
        J['carros']=[c for c in J['carros'] if math.hypot(c[0]/10-1391.5,c[1]/10+1112)>13 and math.hypot(c[0]/10-1530,c[1]/10+1087)>13]
        J['arv']=nv; print('árvores do jardim',sum(jd(a) for a in nv))
    G=[Polygon(und(n[2])) for n in novos]
    for i,g in enumerate(C):
        if i in fora or g is None: continue
        for k in G:
            if g.intersects(k) and g.intersection(k).area>g.area*(.5 if P[i][3]>0 else .3): fora.add(i); break
    # o portal de casa fica no caminho do condomínio, na lateral do bloco do meio
    for g,fc in zip(G,fichas):
        if fc.get('cond') and abs(g.centroid.x+479.8)<4:
            pts=list(g.exterior.coords); best=None
            for a,c in zip(pts,pts[1:]):
                L=math.hypot(c[0]-a[0],c[1]-a[1]); mx,mz=(a[0]+c[0])/2,(a[1]+c[1])/2
                if L>30 and (best is None or mx>best[0]): best=(mx,mz,a,c,L)
            mx,mz,a,c,L=best; s0,s1=(a,c) if a[1]>c[1] else (c,a); t=16/L; nx,nz=(c[1]-a[1])/L,-(c[0]-a[0])/L
            if nx<0: nx,nz=-nx,-nz
            J['casa']=[round(s0[0]+(s1[0]-s0[0])*t,2),round(s0[1]+(s1[1]-s0[1])*t,2),round(nx,4),round(nz,4)]; print('casa',J['casa'])
    # portaria: o telhadinho da garagem é refeito no jogo
    for i,g in enumerate(C):
        if g is not None and abs(g.centroid.x+466.4)<1.5 and -450<g.centroid.y<-442: fora.add(i)
    # calçada larga na frente dos prédios sem muro
    for fc in fichas:
        if 'mur' in fc or fc.get('cond') or fc.get('semcal') or fc['g']<.6: continue
        g=min(G,key=lambda k:k.distance(Point(fc['fx'],fc['fz']))); L=min(14,math.sqrt(g.area)/2+2); o=(fc['g']+1.5)/2; tx,tz=fc['nz'],-fc['nx']; c=(fc['fx']+fc['nx']*o,fc['fz']+fc['nz']*o)
        J['ruas'].append([1,round(fc['g']+3,1),-1,'footway',0,0,e([(c[0]-tx*L,c[1]-tz*L),(c[0]+tx*L,c[1]+tz*L)])])
    cam=[LineString(und(r[6])) for r in J['ruas'] if r[0]==1 and r[1]==5.4]
    J['arv']=[a for a in J['arv'] if not any(k.distance(Point(a[0]/2,a[1]/2))<3.2 for k in cam)]
    # ---- Liceu Molière, nº 728: embasamento na calçada, prédio de salas recuado e os blocos do fundo ----
    ORIG=[i for i,g in enumerate(C) if g is not None and P[i][3]>0 and abs(g.centroid.x+535)<4 and abs(g.centroid.y+487)<4]
    F0=(-522.3,-428.3); T=(.9604,-.2788); N=(.2788,.9604); q4=lambda u0,u1,d0,d1:[(F0[0]+T[0]*u-N[0]*d,F0[1]+T[1]*u-N[1]*d) for u,d in((u0,d0),(u1,d0),(u1,d1),(u0,d1))]
    lic=[('Liceu 728 portão',q4(0,22.6,0,12.5),39,dict(cor='f2ede0',ter=[],lat=dict(t='liso'),l728=1,**{'and':[]})),
         ('Liceu 728 salas',q4(2,22,12.5,24.5),126,dict(cor='f3edd9',ter=[['liso',1]],lat=dict(t='jan',j=17,b=3,w=.6),**{'and':[dict(t='l728',cor='f3edd9')]})),
         ('Liceu 728 corredor',q4(8,22,24.5,63),171,dict(cor='f1ecdf',ter=[['liso',1]],lat=dict(t='cores'),**{'and':[dict(t='jan',j=17,b=3,w=.6)]}))]
    for i,g in enumerate(C):   # a prefeitura repete o prédio de salas num segundo contorno, mais alto: fica só a altura
        if g is not None and i not in fora and math.hypot(g.centroid.x+519,g.centroid.y+475.5)<5 and P[i][3]==171: fora.add(i)
    if ORIG:
        rest=C[ORIG[0]]; fora.add(ORIG[0])
        for nm,q,h,f in lic:
            G.append(Polygon(q)); rest=rest.difference(Polygon(q).buffer(.6)); fc=dict(f,n=nm,fx=round((q[0][0]+q[1][0])/2,1),fz=round((q[0][1]+q[1][1])/2,1),nx=N[0],nz=N[1],g=4.8 if h==39 else 9)
            novos.append([0,1 if h==39 else 5 if h==171 else 4,e(q),h,0,P[ORIG[0]][5],int(f['cor'],16),len(fichas)]); fichas.append(fc)
        for g in getattr(rest.buffer(-.7,join_style=2).buffer(.7,join_style=2),'geoms',[rest]):
            if g.area>300:   # bloco do fundo, virado para a quadra
                v=list(g.simplify(.6).exterior.coords)[:-1]; G.append(g); best=min(((abs(((c[0]+a[0])/2+541.5)*N[0]+((c[1]+a[1])/2+490.5)*N[1])+math.hypot((c[0]+a[0])/2+541.5,(c[1]+a[1])/2+490.5)*.2,a,c) for a,c in zip(v,v[1:]+v[:1]) if math.hypot(c[0]-a[0],c[1]-a[1])>8),key=lambda k:k[0]); a,c=best[1:]
                fichas.append(dict(n='Liceu 728 fundo',cor='e6ebee',ter=[],lat=dict(t='cores'),**{'and':[dict(t='cores')]},fx=round((a[0]+c[0])/2,1),fz=round((a[1]+c[1])/2,1),nx=N[0],nz=N[1],g=0)); novos.append([0,4,e(v),126,0,P[ORIG[0]][5],0xe6ebee,len(fichas)-1])
            elif g.area>30: novos.append([3,4,e(list(g.simplify(.6).exterior.coords)[:-1]),126,0,P[ORIG[0]][5],0xf1ecdf])
        for c in ([(F0[0]-T[0]*6+N[0]*2.2,F0[1]-T[1]*6+N[1]*2.2),(F0[0]+T[0]*25+N[0]*2.2,F0[1]+T[1]*25+N[1]*2.2)],[(-430,-441.5),(-422.5,-444.5),(-424,-452)]): J['ruas'].append([1,8.0 if len(c)==2 else 6.5,-1,'footway',0,0,e(c)])
        J['liceu']=[round(F0[0]+T[0]*11.4,2),round(F0[1]+T[1]*11.4,2),N[0],N[1]]
    J['arv']=[a for a in J['arv'] if math.hypot(a[0]/2+526,a[1]/2+422.5)>4]+[[-1003,-854,25,'g']]
    # ---- Praça São Salvador: as copas ficam nas beiradas; o chafariz, o parquinho e o caramanchão ficam livres ----
    def loc(x,z): dx,dz=x-695,z+43.5; return dx*.8767-dz*.481, dx*.481+dz*.8767
    def livre(x,z):
        u,v=loc(x,z); return not((math.hypot(u,v)<11.5) or (11<u<37 and abs(v)<9.8) or (-39<u<-12 and abs(v)<8.6) or (abs(u)<47 and abs(v)<2.6))
    J['arv']=[a for a in J['arv'] if livre(a[0]/2,a[1]/2)]
    for u,v,t,k in((-34,-13.5,26,'f'),(-22,13.6,25,'g'),(-12,-14.2,24,'g'),(-30,14,22,'g'),(17,-13.8,23,'g'),(27,-14,25,'g'),(22,13.8,22,'g'),(33,13.6,21,'g'),(14,14.4,20,'y')): J['arv'].append([round((695+.8767*u+.481*v)*2),round((-43.5-.481*u+.8767*v)*2),t,k])
    # ---- Largo do Machado: colégio de granito e tijolo em três corpos, praça aberta no meio e as palmeiras imperiais ----
    E0=(871,-488); ET=(.928,-.371); EN=(.371,.928); eq=lambda u0,u1,d0,d1:[(E0[0]+ET[0]*u-EN[0]*d,E0[1]+ET[1]*u-EN[1]*d) for u,d in((u0,d0),(u1,d0),(u1,d1),(u0,d1))]
    esc=[i for i,g in enumerate(C) if g is not None and P[i][3]>0 and i not in fora and any(math.hypot(g.centroid.x-a,g.centroid.y-b)<2 for a,b in((881,-528),(888,-512)))]
    if esc:
        rest=unary_union([C[i].buffer(.3) for i in esc]).buffer(-.3); fora|=set(esc)
        for nm,q,nb in(('LM escola ala oeste',eq(0,11,0,20),2),('LM escola centro',eq(11,37.5,8.5,20),7),('LM escola ala leste',eq(37.5,48.5,-.5,20),2)):
            G.append(Polygon(q)); rest=rest.difference(Polygon(q).buffer(.5))
            fc=dict(n=nm,cor='c4625c',base2=['b7ad9c',12.6],viga=['cfc5b2',.5],ter=[['jan',1,20]]*nb,topo='cornija',lat=J_(t='jan',j=19,cor='f4eedd',b=4,w=.36,h=.6),fx=round((q[0][0]+q[1][0])/2,1),fz=round((q[0][1]+q[1][1])/2,1),nx=EN[0],nz=EN[1],g=.5); fc['and']=[J_(t='jan',j=19,cor='f4eedd',b=nb,w=.4,h=.62,mold='c9bfae')]
            novos.append([0,2,e(q),120,0,P[esc[0]][5],0xc4625c,len(fichas)]); fichas.append(fc)
        for g in getattr(rest.buffer(-.8,join_style=2).buffer(.8,join_style=2),'geoms',[rest]):
            if g.area>30 and g.geom_type=='Polygon': novos.append([10,3,e(list(g.simplify(.8).exterior.coords)[:-1]),118,0,P[esc[0]][5],0xc4625c])
    LG=Polygon([(806,-440),(811,-429),(823,-400),(829,-388),(835,-385),(934,-422),(953,-429),(967,-433),(980,-433),(988,-429),(999,-433),(996,-439),(998,-501),(992,-504),(810,-447)]).buffer(1.5); ADR=Polygon([(766,-440),(784,-446),(792,-450),(815,-440),(832,-388),(814,-371),(781,-373),(774,-388),(764,-414)])
    # a avenida larga entre a praça e a igreja (4 faixas, de meio-fio a meio-fio na foto aérea) e a entrada da igreja, que é calçada de pedra
    for r in J['ruas']:
        q=und(r[6]); nm=J['nomes'][r[2]] if r[2]>=0 else ''
        if nm=='Largo do Machado' and r[1]==18.4: r[1]=25; r[6]=e([(792.5,-446),(797,-433),(803.5,-416),(810,-398)])
        elif nm=='Largo do Machado' and r[1]==9.2 and abs(q[0][0]-828.6)<.6 and abs(q[-1][0]-790)<.6: r[1]=16
        elif r[0]==0 and r[1]==5.2 and abs(q[0][0]-793.5)<.6: r[0]=1; r[1]=2.7
    J['ruas'].append([0,17,J['nomes'].index('Largo do Machado'),'secondary',1,1,e([(810,-398),(816,-386),(816,-373)])])
    J['arv']=[a for a in J['arv'] if not(LG.contains(Point(a[0]/2,a[1]/2)) or ADR.contains(Point(a[0]/2,a[1]/2)) or (880<a[0]/2<912 and -510<a[1]/2<-487))]
    J['arv']+=[[round(x*2),round(z*2),t,'c'] for x,z,t in((830,-451.5,45),(838,-454,47),(846,-456.5,44),(853,-459,46),(862,-462,47),(870,-464.5,45),(835.6,-409,40),(845,-405,43),(858,-408,44),(873,-411,45),(956,-453,34))]
    J['arv']+=[[round(x*2),round(z*2),t,k] for x,z,t,k in((821.5,-444,27,'f'),(833,-445,26,'g'),(842,-441,25,'g'),(827,-434,25,'g'),(838,-433,24,'g'),(852,-452,25,'g'),(876,-459,28,'f'),(892,-460,26,'g'),(899,-470,27,'g'),(899,-478,25,'g'),(885,-468,25,'g'),(920,-479,28,'f'),(919,-463,26,'g'),(932,-471,26,'g'),(934,-484,25,'g'),(946,-474,28,'f'),(947,-462,25,'g'),(961,-482,27,'g'),(961,-467,28,'f'),(966,-453,28,'f'),(971,-439,25,'g'),(980,-476,27,'g'),(992,-469,26,'g'),(990,-456,25,'g'),(991,-439,24,'g'),(974,-489,26,'g'),(991,-485,26,'g'),(951,-491,25,'g'),
      (829,-394,25,'g'),(839,-397,27,'f'),(851,-399,26,'g'),(863,-403,28,'f'),(862,-413,25,'g'),(884,-413,27,'g'),(880,-402,26,'g'),(894,-411,26,'g'),(917,-421,30,'f'), (797,-383,30,'f'),(783,-428,29,'f'),(772,-432,25,'g'),(776,-376,24,'g'))]
    for x,z,g_ in((808.5,-419.5,192),(810.5,-414,192),(812.5,-408.5,192),(792.5,-414.5,35),(797.5,-400.5,35)): J['carros'].append([round(x*10),round(z*10),g_])
    # ---- pracinha da Rua Alice (Largo Maria Portugal): o prédio da lanchonete vai até a linha do muro grafitado, medida pelas fotos de dentro da praça ----
    q=[(-441,265),(-414,300),(-407,297),(-411,285),(-416.5,279),(-420.5,264),(-422,247.5),(-427,247)]; viz=[i for i,g in enumerate(C) if g is not None and P[i][3]>0 and math.hypot(g.centroid.x+401,g.centroid.y-248)<3]
    fc=dict(n='AL prédio da lanchonete, empena do mural',cor='efe6d0',ter=[['loja',1,'2f7a4a','2f7a4a'],['porta',.6,'4a4038'],['loja',1,'2f7a4a','2f7a4a']],lat=J_(t='liso'),fx=-434,fz=256,nx=-.789,nz=-.614,g=.5); fc['and']=[J_(t='jan',j=16,b=4,w=.55,ac=1)]
    novos.append([0,9,e(q),270,0,P[viz[0]][5] if viz else 0,0xefe6d0,len(fichas)]); fichas.append(fc)
    AW=lambda a,b:(-441+.611*a-.792*b,265+.792*a+.611*b)
    J['arv']=[a for a in J['arv'] if not(-456<a[0]/2<-406 and 256<a[1]/2<306 and a[1]/2<311+(a[0]/2+414)*.3)]
    J['arv']+=[[round(AW(a,b)[0]*2),round(AW(a,b)[1]*2),t,k] for a,b,t,k in((18.1,3.2,22,'g'),(22.6,5.6,21,'g'),(37.5,5.2,22,'g'),(30,7,20,'g'),(9.5,16.2,21,'g'),(13,14.6,24,'f'),(15.8,16.2,30,'c'),(18.6,15.2,27,'c'),(23.2,15.4,26,'f'),(26.5,14.6,22,'g'),(31,13.2,21,'g'))]
    J['lugares']['alice']=[round(AW(4.5,9)[0],1),round(AW(4.5,9)[1],1)]
    # ---- Parque Guinle: lago no contorno da foto aérea e a mata em volta ----
    LK=[(382.4,-488.3),(387.9,-484.4),(389.5,-474.9),(395,-469),(400.6,-463.8),(406,-459),(410.1,-454.3),(413.5,-448.5),(414.8,-443.3),(413.2,-437),(408.5,-432.2),(404,-428.5),(399,-425.9),(395.8,-427.5),(392,-431.5),(387,-436.5),(383,-441.5),(380,-447.5),(380.5,-454),(383.5,-460.5),(384.5,-466),(383.5,-472),(381,-479.6),(380,-485)]
    for k,d in enumerate(J['lago']):
        q=und(d)
        if abs(q[0][0]-392.2)<3 and abs(q[0][1]+442.2)<3: J['lago'][k]=e(LK)
    LKP=Polygon(LK).buffer(2.5); RU=unary_union([s.buffer(7) for s,n in ruas]); cam=unary_union([LineString(und(r[6])).buffer(3) for r in J['ruas'] if r[0] not in(0,4) and len(und(r[6]))>1])
    PQ=Polygon([(412,-406),(431,-407),(437,-396),(432,-387),(417,-387),(410,-396)])
    J['arv']=[a for a in J['arv'] if not(LKP.contains(Point(a[0]/2,a[1]/2)) or PQ.contains(Point(a[0]/2,a[1]/2)) or math.hypot(a[0]/2-437,a[1]/2+346.5)<9)]
    import random; rg=random.Random(66); n=0
    for x,z,t,k in((365.8,-479.6,30,'c'),(372.1,-455.9,29,'c'),(376,-470,24,'c'),(433,-430,27,'f'),(430.5,-455,28,'f'),(425,-470,27,'f'),(418,-492,26,'f'),(417,-462,24,'g'),(420,-440,25,'g'),(421,-420,26,'f'),(408,-418,24,'g'),(398,-416,23,'g'),(374,-440,24,'g'),(370,-428,23,'g'),(377,-462,25,'f'),(392,-495,25,'g'),(403,-480,24,'g'),(411,-470,24,'g'),(440,-400,26,'f'),(437,-415,25,'g'),(409,-386,24,'g'),(436,-385,23,'g'),(425,-380,26,'f'),(431,-372,24,'g')):
        p=Point(x,z)
        if not(LKP.contains(p) or RU.contains(p) or cam.contains(p) or PQ.contains(p) or any(g is not None and g.contains(p) for g in C)): J['arv'].append([round(x*2),round(z*2),t,k]); n+=1
    print('guinle: árvores postas',n)
    np_=[]
    for l in J['postes']:
        q=[p for p in und(l) if math.hypot(p[0]-437,p[1]+346.5)>16]
        if len(q)>1: np_.append(e(q))
    J['postes']=np_
    # ---- Cosme Velho: a torrinha genérica sai (a estação é feita à mão), árvores grandes da pracinha da estátua ----
    fora|=set(i for i,g in enumerate(C) if g is not None and math.hypot(g.centroid.x+1449,g.centroid.y-793)<4)
    EST=Polygon([(-1441,780),(-1456,781),(-1470,860),(-1452,862)]).buffer(2)
    J['arv']=[a for a in J['arv'] if not(EST.contains(Point(a[0]/2,a[1]/2)) or math.hypot(a[0]/2+1421.5,a[1]/2-796)<5 or math.hypot(a[0]/2+1449,a[1]/2-771)<13)]
    for x,z,t,k in((-1426,788,27,'f'),(-1414,792,28,'f'),(-1411,806,26,'f'),(-1424,810,25,'g'),(-1430,800,24,'g')):
        p=Point(x,z)
        if not(any(s_.distance(p)<6.5 for s_,n_ in ruas) or any(g is not None and g.contains(p) for g in C)): J['arv'].append([round(x*2),round(z*2),t,k])
    # ---- Largo do Boticário: é um largo de pedra, não uma rua asfaltada em volta de um canteiro ----
    for r in J['ruas']:
        if r[2]>=0 and J['nomes'][r[2]]=='Largo do Boticário': r[0]=4
    LBQ=Polygon([(-1827,658),(-1798,649.5),(-1765,641),(-1757,645),(-1757,668),(-1788,670.5),(-1827,668.5)]); BEC=LineString([(-1782.5,716.5),(-1784.2,679.6),(-1794.6,679.1),(-1798.4,667)]).buffer(4.5)
    J['arv']=[a for a in J['arv'] if not(LBQ.contains(Point(a[0]/2,a[1]/2)) or BEC.contains(Point(a[0]/2,a[1]/2)))]
    J['arv']+=[[round(x*2),round(z*2),t,k] for x,z,t,k in((-1795.3,652.6,20,'c'),(-1815.5,664.5,26,'f'),(-1768,660.5,27,'f'),(-1806,682,25,'g'),(-1776,684.5,24,'g'),(-1822,676,25,'g'),(-1752,658,26,'f'))]
    J['lugares']['rioCarioca']=[-1812.0,672.5]
    # ---- praça da General Glicério: palmeiras altas e copas do canteiro central; sai a casinha solta na calçada do café ----
    J['arv']+=[[round(x*2),round(z*2),t,k] for x,z,t,k in((-646.2,803.5,30,'c'),(-634.8,798,29,'c'),(-634.6,826,31,'c'),(-647,829,28,'c'),(-635.6,808,17,'g'),(-646.5,820,18,'g'))]
    for i,g in enumerate(C):
        if g is not None and math.hypot(g.centroid.x+660,g.centroid.y-827)<2 and g.area<20: fora.add(i)
    # ---- General Glicério, trecho do conjunto: carros no meio-fio, longe das entradas ----
    outras=[l for l,n in ruas if n!=GG]+[LineString(und(r[6])) for r in J['ruas'] if r[3]=='service']
    ggx=lambda z:-641-(z-856)*.0241
    for lado,z0 in((-1,868),(1,874)):
        z=z0
        while z<1072:
            x=ggx(z)+lado*3.75; q=Point(x,z)
            if min(l.distance(q) for l in outras)>9 and int(z)%5: J['carros'].append([round(x*10),round(z*10),314 if lado<0 else 0])
            z+=10.5 if int(z*7)%3 else 21
    # ---- em frente ao Liceu: a mata do outro lado da rua, três carros no meio-fio e o pátio atrás do portão verde ----
    dR=(.989,-.1465); sR=(.1465,.989); R0=(-514.6,-418.0); pr=lambda x,o:(R0[0]+(x-R0[0])+sR[0]*o,R0[1]+(x-R0[0])*dR[1]/dR[0]+sR[1]*o)
    J['arv']=[a for a in J['arv'] if not(-590<a[0]/2<-490 and a[3]=='g' and 4<(a[1]/2-pr(a[0]/2,0)[1])<9)]
    for k in range(30):
        x=-586+k*3.2; o=10.2+((k*7)%5)*1.7; p=pr(x,o); J['arv'].append([round(p[0]*2),round(p[1]*2),11+(k*5)%6,'g'])
    for x,o,t in((-548,10,30),(-527,9.6,31),(-501,9.8,29)): p=pr(x,o); J['arv'].append([round(p[0]*2),round(p[1]*2),t,'g'])
    for x in(-560,-534.5,-497): p=pr(x,3.55); J['carros'].append([round(p[0]*10),round(p[1]*10),172])
    # nada de árvore na passagem do Liceu; o poste do casarão sai da frente da sacada e vai para o meio-fio
    J['arv']=[a for a in J['arv'] if not(-537<a[0]/2<-519 and -470<a[1]/2<-424)]
    for k,l in enumerate(J['postes']):
        q=und(l)
        if any(math.hypot(x+538.8,z+419.8)<1 for x,z in q): J['postes'][k]=e([pr(x,-5.75) if math.hypot(x+538.8,z+419.8)<1 else (x,z) for x,z in q])
    J['ruas'].append([1,6.0,-1,'footway',0,0,e([(-524.6,-428),(-528,-440),(-533,-456)])])
    J['arv']=[a for a in J['arv'] if not(-9<(a[0]/2+522.3)*.9604-(a[1]/2+428.3)*.2788<9 and 23<-((a[0]/2+522.3)*.2788+(a[1]/2+428.3)*.9604)<67)]+[[round((-522.3+.9604*-5.2-.2788*27.5)*2),round((-428.3-.2788*-5.2-.9604*27.5)*2),27,'g']]  # quadra livre; a mangueira do pátio
    # ---- Aterro e Praia do Flamengo: saem as casinhas genéricas da areia, o teatro e a estação (viram modelos próprios); palmeiral no gramado ----
    for i,g in enumerate(C):
        if g is None: continue
        cx,cz=g.centroid.x,g.centroid.y
        if math.hypot(cx-794.2,cz+353.5)<2 or (1640<cx<1760 and -300<cz<160 and g.area<35) or math.hypot(cx-1598.5,cz-119.9)<3 or math.hypot(cx-1655.6,cz+67.2)<3 or math.hypot(cx-1659.4,cz+24.5)<3: fora.add(i)
    AT_l=[LineString(und(r[6])) for r in J['ruas'] if r[3] in('footway','cycleway') and len(und(r[6]))>1]
    AT_l=[l for l in AT_l if l.distance(Point(1650,-150))<420]
    AT_cal=[l for l in AT_l if l.length>1500]
    AT_x=[Polygon([(1611,134.2),(1600.5,101),(1586,105.6),(1596.5,138.8)]).buffer(4),Polygon([(1528.4,-146.6),(1532.4,-95.6),(1578.6,-98.6),(1574.6,-149.4)]).buffer(1.5),LineString([(1450,-219.8),(1574,-192.6)]).buffer(5.5),Polygon([(1629.5,-100),(1667,-98),(1681,-4),(1647.5,-1)]).exterior.buffer(1.6),LineString([(1637.2,-97),(1652,-9)]).buffer(5.5),Polygon([(1646,-82),(1666,-82),(1666,-49),(1650,-49)]).buffer(1),Polygon([(1680,-93),(1724,-93),(1724,-70),(1680,-70)])]+[l.buffer(6 if l.length>1500 else 3.2) for l in AT_cal]
    J['arv']=[a for a in J['arv'] if not(1420<a[0]/2<1760 and any(k.contains(Point(a[0]/2,a[1]/2)) for k in AT_x))]
    import random as _rd
    _r=_rd.Random(65); n=0
    while n<34:
        x=1606+_r.random()*50; z=-330+_r.random()*250; p=Point(x,z)
        if any(l.distance(p)<4.5 for l in AT_l) or any(k.distance(p)<3 for k in AT_x) or any(math.hypot(a[0]/2-x,a[1]/2-z)<6 for a in J['arv']): continue
        J['arv'].append([round(x*2),round(z*2),18+int(_r.random()*9),'c']); n+=1
    J['predios']=[b for i,b in enumerate(P) if i not in fora]+novos+sobras; J['arq']=fichas
    # árvores que cairiam dentro dos prédios redesenhados
    J['arv']=[a for a in J['arv'] if not any(k.buffer(.8).contains(Point(a[0]/2,a[1]/2)) for k in G)]
    print('fichas de arquitetura',len(fichas),'prédios',len(J['predios']))
