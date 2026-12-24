"""Gera o bairro do jogo (Laranjeiras, Largo do Machado e Flamengo até a praia) a partir do print do mapa.
Saídas: bairro-chao.png (mapa de pintura do chão), bairro.json (prédios, árvores, lugares, limites), bairro-mapa.png (minimapa).
Escala: 1 pixel do print = 1,6 unidades do jogo (atravessar o bairro a pé leva uns 6 minutos)."""
import cv2, numpy as np, json, math, random

SRC = '/mnt/user-data/uploads/833d8cb8-image.png'
OUT = '/home/claude/work/bairro/out/'
S, PX0, PY0 = 1.6, 1600, 500             # pixel do print -> mundo: x = (px-PX0)*S, z = (py-PY0)*S
X0, X1, Y0, Y1 = 900, 2300, 100, 900     # recorte que vira o chão do jogo
TW, TH = 2048, 1170                      # textura do chão
random.seed(7); np.random.seed(7)
w2 = lambda px, py: [round(float(px - PX0) * S, 1), round(float(py - PY0) * S, 1)]
E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))

im = cv2.imread(SRC)
m = np.load('/home/claude/work/bairro/masks.npz')
H, W = im.shape[:2]

# limites do mundo: do Cosme Velho até a praia, do Catete (Dois de Dezembro) até o pé do morro
POLY = np.array([(965, 640), (1000, 560), (1090, 470), (1200, 400), (1330, 330), (1400, 262), (1560, 200), (1750, 160), (1950, 145),
                 (2140, 140), (2236, 200), (2240, 560), (2205, 700), (2060, 762), (1880, 800), (1720, 830), (1500, 852), (1400, 862),
                 (1250, 805), (1100, 762), (990, 722)], np.int32)
inpoly = np.zeros((H, W), np.uint8); cv2.fillPoly(inpoly, [POLY], 1)

ui = np.zeros((H, W), np.uint8); ui[:122] = 1; ui[:, :72] = 1; ui[1015:, 1150:1480] = 1
road = m['road'].astype(np.uint8); road[ui > 0] = 0
road = cv2.morphologyEx(road, cv2.MORPH_CLOSE, E(5))
n, lab, st, _ = cv2.connectedComponentsWithStats(road, 8); keep = st[:, 4] >= 60; keep[0] = False; road = keep[lab].astype(np.uint8)
traffic = cv2.morphologyEx(m['traffic'].astype(np.uint8), cv2.MORPH_CLOSE, E(5))
water = cv2.morphologyEx(m['water'].astype(np.uint8), cv2.MORPH_CLOSE, E(11)); water[ui > 0] = 0
water = cv2.morphologyEx(water, cv2.MORPH_OPEN, E(5))
sand = cv2.morphologyEx(m['sand'].astype(np.uint8), cv2.MORPH_CLOSE, E(5)) & (1 - water)
green = cv2.morphologyEx(m['green'].astype(np.uint8), cv2.MORPH_CLOSE, E(7)); green[ui > 0] = 0
road_w = cv2.dilate(road, E(3)) & (1 - water)               # ruas um pouco mais largas: cabem carros e pelúcias
side = cv2.dilate(road_w, E(7)) & (1 - road_w) & (1 - water) # calçadas
green = green & (1 - road_w) & (1 - water)
main = cv2.dilate(traffic, E(9))                             # ruas principais (Laranjeiras, Pinheiro Machado, Aterro...)

# ---------- textura do chão: R asfalto, G calçada, B grama, A areia; água = transparente ----------
def up(mask):
    c = mask[Y0:Y1, X0:X1].astype(np.float32)
    return cv2.resize(c, (TW, TH), interpolation=cv2.INTER_LINEAR)
R, G, B, A = up(road_w), up(side), up(green), up(sand)
WAT = cv2.GaussianBlur(up(water), (5, 5), 0)
for c in (R, G, B, A): c[:] = cv2.GaussianBlur(c, (3, 3), 0)
rgb = (np.clip(np.dstack([R, G, B]), 0, 1) * 255).astype(np.uint8)
cv2.imwrite(OUT + 'bairro-chao.png', rgb[..., ::-1])                 # R asfalto, G calçada, B grama
praia = (np.clip(np.dstack([A, WAT, np.zeros_like(A)]), 0, 1) * 255).astype(np.uint8)
cv2.imwrite(OUT + 'bairro-praia.png', praia[..., ::-1])              # R areia, G mar


# ---------- relevo: o vale da Rua das Laranjeiras sobe até o Cosme Velho; Rua Alice, Pereira da Silva, Guinle e General Glicério são ladeiras ----------
VS = 0.9   # metro de altura -> unidades do jogo (um pouco exagerado de propósito: ladeira boa de skate)
SPINES = [[(975, 690, 58), (1060, 700, 52), (1150, 712, 45), (1230, 650, 35), (1300, 630, 30), (1420, 605, 24), (1470, 540, 18), (1550, 470, 14), (1650, 440, 10), (1760, 400, 7), (1900, 340, 5), (2050, 330, 3), (2180, 330, 1)],
          [(1640, 430, 10), (1660, 560, 10), (1690, 700, 8), (1720, 830, 6), (1730, 900, 5)]]
spine = np.zeros((H, W), np.uint8); pts_e = []
for sp in SPINES:
    for (xa, ya, ea), (xb, yb, eb) in zip(sp, sp[1:]):
        n_ = int(max(abs(xb - xa), abs(yb - ya))) + 1
        for t in np.linspace(0, 1, n_): pts_e.append((xa + (xb - xa) * t, ya + (yb - ya) * t, ea + (eb - ea) * t))
        cv2.line(spine, (xa, ya), (xb, yb), 1, 3)
pts_e = np.array(pts_e, np.float32)
gx_, gy_ = np.meshgrid(np.arange(X0 - 200, X1 + 200, 2, dtype=np.float32), np.arange(Y0 - 200, Y1 + 200, 2, dtype=np.float32))
# altura de base: a do ponto do vale mais perto
base = np.zeros_like(gx_)
best = np.full_like(gx_, 1e9)
for x, y, e in pts_e[::3]:
    d2 = (gx_ - x) ** 2 + (gy_ - y) ** 2; m_ = d2 < best; best[m_] = d2[m_]; base[m_] = e
flat = cv2.dilate(spine, E(45)) | (water | sand)
flat_e = np.zeros((H, W), np.uint8); fx = (np.arange(W)[None, :] > 1765) & (np.arange(H)[:, None] > 0); flat_e[fx] = 1
flat = flat | (flat_e & inpoly) | (flat_e & (np.arange(H)[:, None] > 560) & (np.arange(W)[None, :] > 1765))
dflat = cv2.distanceTransform((flat == 0).astype(np.uint8), cv2.DIST_L2, 5)
doutp = cv2.distanceTransform(inpoly, cv2.DIST_L2, 5) * 0 + cv2.distanceTransform((1 - inpoly).astype(np.uint8), cv2.DIST_L2, 5)
def samp(a): return cv2.remap(a.astype(np.float32), gx_, gy_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
df, do_ = samp(dflat), samp(doutp)
sea_side = (gx_ > 2120)
hill = 0.24 * np.maximum(0, df - 6) ** 1.05
hill = np.minimum(hill, 110) + np.where(sea_side, 0, 0.9 * do_)   # para fora do limite, o morro sobe forte (vira a borda do mundo)
elev = base + hill
elev = np.where(samp(water) > 0.5, -2.0, elev)
elev = np.where(samp(sand) > 0.5, np.minimum(elev, 1.0), elev)
elev = cv2.GaussianBlur(elev, (0, 0), 6)
hu = np.clip(elev * VS, -2, 400)   # unidades do jogo
enc = np.clip(np.round((hu + 10) * 100), 0, 65535).astype(np.uint16)  # 1 cm de precisão, deslocado 10 unidades
hp = np.dstack([(enc >> 8).astype(np.uint8), (enc & 255).astype(np.uint8), np.zeros_like(enc, np.uint8)])
cv2.imwrite(OUT + 'bairro-relevo.png', hp[..., ::-1])
HMAP = {'x0': round(float(X0 - 200 - PX0) * S, 1), 'z0': round(float(Y0 - 200 - PY0) * S, 1), 'passo': 2 * S, 'w': int(gx_.shape[1]), 'h': int(gx_.shape[0])}
def hpx(px, py):  # altura (unidades) num ponto do print
    i = int(round((py - (Y0 - 200)) / 2)); j = int(round((px - (X0 - 200)) / 2)); i = min(max(i, 0), hu.shape[0] - 1); j = min(max(j, 0), hu.shape[1] - 1)
    return float(hu[i, j])
print('relevo: min', float(hu.min()), 'max', float(hu.max()), 'Cosme Velho', hpx(1000, 690), 'Liceu', hpx(1440, 300), 'Alice alto', hpx(1150, 520), 'Glicerio', hpx(1394, 780), 'Largo', hpx(1902, 334), 'Guinle', hpx(1690, 318))

# ---------- prédios e casas ----------
block = ((1 - road_w) & (1 - side) & (1 - green) & (1 - water) & (1 - sand)).astype(np.uint8)
block[:Y0] = 0; block[Y1:] = 0; block[:, :X0] = 0; block[:, X1:] = 0; block[ui > 0] = 0
blockE = cv2.erode(block, E(3))
src = (road_w == 0).astype(np.uint8)
dist, labels = cv2.distanceTransformWithLabels(src, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
zy, zx = np.nonzero(src == 0)
distMain = cv2.distanceTransform((main == 0).astype(np.uint8), cv2.DIST_L2, 5)
distSea = cv2.distanceTransform(((water | sand) == 0).astype(np.uint8), cv2.DIST_L2, 5)
occ = np.zeros((H, W), np.uint8)
inner = cv2.dilate(inpoly, E(41))  # um pouco além do limite também tem prédios (só de enfeite)

PAL = ['#f4efe6', '#efe3cf', '#f2d4cc', '#cfe0ea', '#f1dc9a', '#e7b49a', '#cfe6d2', '#d9d6d0', '#f6f2ea', '#e9cfa8', '#bcd3e6', '#f0c8b8']
HOUSE = ['#f3d36b', '#f29e8e', '#9fd1e8', '#a8dba8', '#f6f1e7', '#e9a46a', '#c7b3e6', '#f7c6d9']
buildings, houses = [], []
SPECIAL = []  # áreas reservadas para lugares especiais (sem prédio comum)
def reserve(px, py, r): SPECIAL.append((px, py, r)); cv2.circle(occ, (int(px), int(py)), int(r), 1, -1)

LM = {  # lugares (em pixels do print)
    'casa': (1496, 312), 'liceu': (1440, 300), 'casaAntiga': (1298, 505), 'vo': (2000, 252),
    'largo': (1902, 334), 'guinle': (1690, 318), 'saoSalvador': (1822, 452), 'glicerio': (1394, 780),
    'alice': (1287, 656), 'rioCarioca': (1060, 690), 'cosmeVelho': (1010, 660), 'aterro': (2110, 420), 'praia': (2196, 420), 'skate': (2098, 228),
    'guanabara': (1630, 585), 'estacioDeSa': (2190, 680),
}
for k, r in [('skate', 14), ('casa', 9), ('liceu', 11), ('largo', 16), ('saoSalvador', 12), ('glicerio', 12), ('alice', 10), ('vo', 8), ('casaAntiga', 7), ('cosmeVelho', 8)]:
    reserve(*LM[k], r)

def rect_pts(cx, cy, w, d, th):
    c, s = math.cos(th), math.sin(th); hw, hd = w / 2, d / 2
    return np.array([(cx + c * x - s * y, cy + s * x + c * y) for x, y in ((-hd, -hw), (hd, -hw), (hd, hw), (-hd, hw))], np.float32)

def try_place(px, py, w, d, th):
    pts = rect_pts(px, py, w, d, th)
    mn = np.floor(pts.min(0)).astype(int); mx = np.ceil(pts.max(0)).astype(int)
    if mn[0] < 0 or mn[1] < 0 or mx[0] >= W or mx[1] >= H: return False
    tmp = np.zeros((mx[1] - mn[1] + 1, mx[0] - mn[0] + 1), np.uint8)
    cv2.fillPoly(tmp, [np.round(pts - mn).astype(np.int32)], 1)
    sub_b = blockE[mn[1]:mx[1] + 1, mn[0]:mx[0] + 1]; sub_o = occ[mn[1]:mx[1] + 1, mn[0]:mx[0] + 1]
    if (tmp & (1 - sub_b)).sum() > tmp.sum() * 0.04 or (tmp & sub_o).any(): return False
    cv2.fillPoly(occ, [np.round(rect_pts(px, py, w + 1.2, d + 1.2, th)).astype(np.int32)], 1)
    return True

def zone_height(px, py):
    dm, ds = distMain[py, px], distSea[py, px]
    if px > 1950 and ds < 140: return random.uniform(44, 64), 'b'
    if px > 1760: return random.uniform(30, 52), 'b'
    if dm < 22: return random.uniform(24, 46), 'b'
    if dm > 55 and (py < 470 or py > 690) and px < 1700: return random.uniform(7, 12), 'h'
    return random.uniform(14, 34), 'b'

cand = [(x, y) for y in range(Y0, Y1, 3) for x in range(X0, X1, 3) if blockE[y, x] and inner[y, x]]
random.shuffle(cand)
for passno in range(2):
    for (x, y) in cand:
        x += random.uniform(-1, 1); y += random.uniform(-1, 1); xi, yi = int(x), int(y)
        if not blockE[yi, xi] or occ[yi, xi]: continue
        d0 = dist[yi, xi]
        h, kind = zone_height(xi, yi)
        if kind == 'h': w, d = random.uniform(5.5, 8.5), random.uniform(5, 7.5)
        else: w, d = random.uniform(7, 13), random.uniform(7, 12)
        if passno == 0 and not (d / 2 + 0.8 <= d0 <= d / 2 + 3.2): continue
        if passno == 1 and d0 < 6: continue
        li = labels[yi, xi] - 1; rx, ry = zx[li], zy[li]
        th = math.atan2(ry - y, rx - x)  # a frente do prédio olha para a rua
        if not try_place(x, y, w, d, th): continue
        wx_, wz_ = w2(x, y); out = 0 if inpoly[yi, xi] else 1
        if kind == 'h': houses.append([wx_, wz_, round(w * S, 1), round(d * S, 1), round(th, 3), round(h, 1), random.randrange(len(HOUSE)), out])
        else: buildings.append([wx_, wz_, round(w * S, 1), round(d * S, 1), round(th, 3), round(h, 1), random.randrange(len(PAL)), out])

# ---------- árvores ----------
trees = []
def add_tree(px, py, s, k): trees.append(w2(px, py) + [round(s, 2), k])
gy, gx = np.nonzero(green[Y0:Y1, X0:X1]); gy += Y0; gx += X0
for i in np.random.permutation(len(gx)):
    x, y = gx[i], gy[i]
    if random.random() > (0.03 if inpoly[y, x] else 0.012): continue
    if occ[y, x]: continue
    add_tree(x + random.uniform(-.5, .5), y + random.uniform(-.5, .5), random.uniform(0.9, 1.5), random.choice(['g', 'g', 'g', 'y', 'p']) if inpoly[y, x] else 'g')
    cv2.circle(occ, (int(x), int(y)), 3, 1, -1)
sy, sx = np.nonzero(side[Y0:Y1, X0:X1]); sy += Y0; sx += X0
for i in np.random.permutation(len(sx)):  # árvores de calçada (Laranjeiras é bem arborizada)
    x, y = sx[i], sy[i]
    if not inner[y, x] or occ[y, x] or random.random() > 0.022: continue
    add_tree(x, y, random.uniform(0.7, 1.05), random.choice(['g', 'g', 'g', 'g', 'y', 'p']))
    cv2.circle(occ, (int(x), int(y)), 4, 1, -1)
by, bx = np.nonzero((blockE & (1 - occ))[Y0:Y1, X0:X1]); by += Y0; bx += X0
for i in np.random.permutation(len(bx)):  # quintais e miolos de quadra
    x, y = bx[i], by[i]
    if random.random() > 0.01: continue
    add_tree(x, y, random.uniform(0.8, 1.3), random.choice(['g', 'g', 'y'])); cv2.circle(occ, (int(x), int(y)), 3, 1, -1)

# postes nas ruas principais
lamps = []
my, mx_ = np.nonzero((side & main)[Y0:Y1, X0:X1]); my += Y0; mx_ += X0
lampOcc = np.zeros((H, W), np.uint8)
for i in np.random.permutation(len(mx_)):
    x, y = mx_[i], my[i]
    if lampOcc[y, x] or not inner[y, x]: continue
    lamps.append(w2(x, y)); cv2.circle(lampOcc, (int(x), int(y)), 14, 1, -1)

# morros em volta (Santa Teresa, Corcovado, Dona Marta) e a baía: cenário de fundo
hills = []
P = POLY.astype(np.float32); cxp, cyp = P.mean(0)
for i in range(len(P)):
    a, b = P[i], P[(i + 1) % len(P)]
    if a[0] > 2120 and b[0] > 2120: continue  # lado do mar
    L = np.linalg.norm(b - a); n_ = max(1, int(L / 90))
    for k in range(n_):
        p = a + (b - a) * (k + 0.5) / n_; o = p - (cxp, cyp); o /= np.linalg.norm(o)
        if p[0] > 2050 and p[1] > 600: continue  # Botafogo/enseada: fica aberto
        q = p + o * random.uniform(70, 120)
        hills.append(w2(*q) + [round(random.uniform(110, 190), 1), round(random.uniform(50, 120), 1)])
def ll(lat, lng): return w2(1280 + (lng + 43.1947457) * 37074, 601 - (lat + 22.937588) * 40258)
peaks = {'paoDeAcucar': ll(-22.9486, -43.1566) + [230, 140], 'urca': ll(-22.9506, -43.1636) + [130, 180], 'corcovado': ll(-22.9519, -43.2105) + [400, 300], 'donaMarta': ll(-22.9455, -43.1965) + [190, 220], 'santaTeresa': ll(-22.9235, -43.1925) + [150, 300]}

# contorno do mar (para a água e a areia)
cnts, _ = cv2.findContours(water[Y0 - 60:Y1 + 60, X0:X1 + 300].copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
sea = []
for c in cnts:
    if cv2.contourArea(c) < 400: continue
    c = cv2.approxPolyDP(c, 1.5, True).reshape(-1, 2)
    sea.append([w2(x + X0, y + Y0 - 60) for x, y in c])

data = {
    'escala': S, 'origem': [PX0, PY0], 'chao': {'x0': w2(X0, Y0)[0], 'z0': w2(X0, Y0)[1], 'x1': w2(X1, Y1)[0], 'z1': w2(X1, Y1)[1]},
    'limite': [w2(x, y) for x, y in POLY],
    'lugares': {k: w2(*v) for k, v in LM.items()},
    'predios': buildings, 'casas': houses, 'arvores': trees, 'postes': lamps, 'morros': hills, 'picos': peaks, 'mar': sea,
    'relevo': HMAP, 'paleta': PAL, 'paletaCasas': HOUSE,
}
json.dump(data, open(OUT + 'bairro.json', 'w'), separators=(',', ':'))
print('predios', len(buildings), 'casas', len(houses), 'arvores', len(trees), 'postes', len(lamps), 'morros', len(hills), 'mar', len(sea))

# ---------- minimapa (desenho simples, com cores de brinquedo) ----------
mm = np.zeros((Y1 - Y0, X1 - X0, 3), np.uint8); mm[:] = (214, 226, 232)
crop = lambda a: a[Y0:Y1, X0:X1] > 0
mm[crop(block)] = (226, 232, 238); mm[crop(green)] = (122, 201, 133); mm[crop(sand)] = (150, 221, 245); mm[crop(water)] = (225, 175, 90)
mm[crop(side)] = (205, 212, 218); mm[crop(road_w)] = (255, 255, 255); mm[crop(main & road_w)] = (120, 214, 255)
for b_ in buildings + houses:
    px = b_[0] / S + PX0 - X0; py = b_[1] / S + PY0 - Y0
    pts = rect_pts(px, py, b_[2] / S, b_[3] / S, b_[4]); cv2.fillPoly(mm, [np.round(pts).astype(np.int32)], (196, 186, 178) if b_ in buildings else (150, 170, 230))
outside = np.ones((Y1 - Y0, X1 - X0), np.uint8); cv2.fillPoly(outside, [POLY - (X0, Y0)], 0)
mm[outside > 0] = (mm[outside > 0] * 0.55 + np.array([200, 200, 200]) * 0.45).astype(np.uint8)
cv2.polylines(mm, [POLY - (X0, Y0)], True, (40, 70, 110), 3, cv2.LINE_AA)
cv2.imwrite(OUT + 'bairro-mapa.png', mm)
np.save(OUT + 'mm_meta.npy', np.array([X0, Y0, X1, Y1]))
