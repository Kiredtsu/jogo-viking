"""Gera o terreno de Skarnvik para a Unreal (1009 x 1009, 1 m por ponto) e uma prévia.
Uso: python Ferramentas/gerar_terreno.py   Precisa de numpy, scipy e pillow."""
import json, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom, distance_transform_edt

N = 1009
SAIDA = os.path.join(os.path.dirname(__file__), "..", "docs", "mundo")
rng = np.random.default_rng(793)
y, x = np.mgrid[0:N, 0:N].astype(float)          # x = leste, y = sul, em metros

# lugares: x, y, altura desejada, raio plano
LUGARES = {
    "vila":          (505, 470, 5, 85),
    "cais":          (415, 475, 1.5, 16),
    "casa_halvard":  (560, 590, 12, 18),
    "morro_florido": (640, 680, 62, 11),
    "praia":         (640, 905, 1.6, 34),
    "ponta_do_bau":  (815, 912, 2, 16),
    "floresta":      (770, 520, 42, 45),
    "salao":         (800, 235, 104, 34),
    "lago":          (690, 390, 19, 0),
}
TRILHAS = [
    [(640, 905), (690, 840), (640, 770), (640, 680), (600, 630), (560, 590), (505, 510), (505, 470)],
    [(505, 470), (600, 480), (690, 510), (770, 520), (850, 430), (800, 345), (860, 285), (800, 235)],
    [(640, 905), (730, 908), (815, 912)],
    [(505, 470), (415, 475)],
]
RIO = [(610, 120), (625, 250), (690, 390), (610, 415), (540, 395), (440, 400), (380, 405)]

def ruido(celulas):
    g = rng.standard_normal((celulas + 3, celulas + 3))
    z = zoom(g, (N + 2 * N // celulas) / (celulas + 3), order=3)
    return z[:N, :N] / z.std()

def fbm(base, oitavas=6):
    t, a = np.zeros((N, N)), 1.0
    for i in range(oitavas):
        t += a * ruido(base * 2 ** i); a *= .5
    return t / t.std()

def suave(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def linha(pontos, passo=1.0):
    p = np.array(pontos, float); s = [p[0]]
    # curva suave que passa por todos os pontos (Catmull-Rom)
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    for i in range(1, len(q) - 2):
        n = int(np.hypot(*(q[i + 1] - q[i])) / passo)
        for t in np.linspace(0, 1, n + 1)[1:]:
            a, b, c, d = q[i - 1:i + 3]
            s.append(.5 * (2*b + (c - a)*t + (2*a - 5*b + 4*c - d)*t*t + (3*b - a - 3*c + d)*t**3))
    return np.clip(np.array(s), 0, N - 1)

def perto(l):
    m = np.ones((N, N), bool); k = np.full((N, N), 0)
    ij = np.round(l).astype(int); m[ij[:, 1], ij[:, 0]] = False; k[ij[:, 1], ij[:, 0]] = np.arange(len(l))
    d, (iy, ix) = distance_transform_edt(m, return_indices=True)
    return d, k[iy, ix]

grande, medio, fino = fbm(3), fbm(9), fbm(40, 4)
crista = 1 - np.abs(fbm(5)); crista = (crista - crista.min()) / np.ptp(crista)

# costa: fiorde a oeste, mar aberto ao sul, outra margem do fiorde ao longe
costa_x = 385 + 22 * grande[:, 400:401] + 26 * np.exp(-((y - 475) / 70) ** 2)
costa_y = 938 + 7 * medio[900:901, :]
terra = np.minimum(x - costa_x, costa_y - y)
oposta = 95 + 18 * grande[:, 60:61] - x - 260 * suave(780, 960, y)
d = np.maximum(terra, oposta)

base = np.where(d > 0, 34 * suave(0, 260, d) + .05 * np.clip(d, 0, 40), -38 * suave(0, 120, -d) - .04 * np.clip(-d, 0, 60))
mont = suave(330, 60, y) * suave(20, 170, terra) + .75 * suave(790, 1000, x) * suave(40, 200, terra)
mont = np.maximum(np.clip(mont, 0, 1.1), suave(8, 130, oposta))
h = base + mont * (50 + 135 * crista ** 1.6) + suave(5, 90, d) * (5 * medio + 1.1 * fino) + mont * 5 * fino
h += 20 * np.exp(-(((x - 640) ** 2 + (y - 680) ** 2) / 95 ** 2)) * suave(20, 90, terra)

for nome, (px, py, alt, raio) in LUGARES.items():
    if raio:
        w = 1 - suave(raio, raio * 1.9 + 45, np.hypot(x - px, y - py))
        h = h * (1 - w) + (alt + .25 * fino) * w

# erosão simples: encostas acima de 45 graus escorregam (menos nas montanhas)
for _ in range(25):
    gy, gx = np.gradient(h); forte = suave(1.0, 1.7, np.hypot(gx, gy))
    h = h * (1 - .5 * forte) + gaussian_filter(h, 2) * .5 * forte

# lago e rio, sempre descendo
lr = linha(RIO); dr, kr = perto(lr)
hr = np.array([h[int(b), int(a)] for a, b in lr]); hr = np.minimum.accumulate(hr) - 1.5
hr = gaussian_filter(np.maximum(hr, np.linspace(hr[0], -1.2, len(hr)) * 0 - 1.2), 12)
w = 1 - suave(4, 26, dr); h = np.where(w > 0, np.minimum(h, h * (1 - w) + hr[kr] * w), h)
lx, ly, la, _ = LUGARES["lago"]; dl = np.hypot((x - lx) / 1.25, y - ly) + 2 * medio
nivel_lago = float(hr[np.argmin(np.hypot(lr[:, 0] - lx, lr[:, 1] - ly))])
w = 1 - suave(26, 62, dl); h = h * (1 - w) + (nivel_lago - 4 * (1 - suave(8, 34, dl)) + 1.2 * suave(26, 40, dl)) * w

# trilhas: altura suave ao longo do caminho
dt_total = np.full((N, N), 1e9)
def abrir_trilhas(h, largura):
    for t in TRILHAS:
        l = linha(t); dt, kt = perto(l)
        ht = np.array([h[int(b), int(a)] for a, b in l]); k = np.abs(np.subtract.outer(np.arange(len(l)), np.arange(len(l)))) * .34
        ht = ((ht[None] + k).min(1) + (ht[None] - k).max(1)) / 2          # nunca passa de ~19 graus
        ht = gaussian_filter(ht, 6, mode="nearest")
        w = 1 - suave(3, largura, dt); h = h * (1 - w) + ht[kt] * w
        np.minimum(dt_total, dt, out=dt_total)
    return h
h = abrir_trilhas(h, 30)

# mirante: abre a vista do morro para a vila
mx, my = LUGARES["morro_florido"][:2]; vx, vy = LUGARES["vila"][:2]
ang = np.arctan2(y - my, x - mx) - np.arctan2(vy - my, vx - mx); ang = np.abs((ang + np.pi) % (2 * np.pi) - np.pi)
r1 = np.hypot(x - mx, y - my); topo_m = float(np.median(h[r1 < 5]))
w = (1 - suave(.42, .8, ang)) * suave(7, 14, r1) * (1 - suave(170, 230, r1))
h = h * (1 - w) + np.minimum(h, topo_m - .31 * np.clip(r1 - 8, 0, None)) * w
h = np.maximum(h, np.where(w > .01, 4.0, -99))
# lugares de novo planos, agora na altura em que a trilha chega
for nome, (px, py, alt, raio) in LUGARES.items():
    if raio:
        r2 = np.hypot(x - px, y - py); alvo = float(np.median(h[r2 < 5]))
        w = 1 - suave(raio * .75, raio * 1.35 + 8, r2); w *= suave(4, 14, dr)
        h = h * (1 - w) + (alvo + .12 * fino) * w
h = abrir_trilhas(h, 22)
# nada de poças abaixo do mar em terra firme
seco = (terra > 8) & (dr > 14) & (dl > 45); h = np.where(seco, np.maximum(h, .7 + .03 * np.clip(terra, 0, 40)), h)
h = gaussian_filter(h, .8)

gy, gx = np.gradient(h); incl = np.degrees(np.arctan(np.hypot(gx, gy)))
masc = {
    "trilha": 1 - suave(1.5, 4, dt_total),
    "neve": suave(150, 190, h + 8 * medio) * (1 - suave(42, 55, incl)),
    "rocha": suave(33, 44, incl),
    "areia_preta": (1 - suave(3, 5.5, h + .5 * medio)) * suave(700, 780, y) + (h < .4),
}
masc["areia_preta"] = np.clip(masc["areia_preta"], 0, 1)
masc["flores"] = (1 - suave(70, 120, np.hypot(x - 640, y - 680))) * (1 - masc["rocha"]) * suave(8, 16, h)
masc["bosque"] = suave(-.1, .5, medio + 1.4 * np.exp(-(((x - 770) ** 2 + (y - 520) ** 2) / 130 ** 2))) * (1 - suave(28, 38, incl)) * suave(8, 16, h) * (1 - suave(120, 150, h)) * (1 - masc["flores"]) * suave(4, 9, dt_total)
masc["grama"] = np.clip(1 - sum(masc[k] for k in ("trilha", "neve", "rocha", "areia_preta")), 0, 1)

if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    # Unreal: 32768 = nível do mar; escala Z 100 -> 128 unidades por metro
    Image.fromarray(np.clip(32768 + h * 128, 0, 65535).astype(np.uint16)).save(os.path.join(SAIDA, "skarnvik_altura.png"))
    for k, v in masc.items():
        Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).save(os.path.join(SAIDA, f"skarnvik_{k}.png"))
    meio = (N - 1) / 2
    pos = {k: {"X": round((a - meio) * 100), "Y": round((b - meio) * 100), "Z": round(float(h[int(b), int(a)]) * 100)} for k, (a, b, *_ ) in LUGARES.items()}
    cam = [[{"X": round((a - meio) * 100), "Y": round((b - meio) * 100)} for a, b in linha(t)[::20]] for t in TRILHAS]
    rio = [{"X": round((a - meio) * 100), "Y": round((b - meio) * 100), "Z": round(float(hr[i]) * 100 + 60)} for i, (a, b) in list(enumerate(lr))[::20]]
    json.dump({"unidade": "cm, com o terreno centrado em 0,0", "nivel_do_mar_Z": 0, "nivel_do_lago_Z": round(nivel_lago * 100 + 40), "lugares": pos, "trilhas": cam, "rio": rio}, open(os.path.join(SAIDA, "skarnvik_lugares.json"), "w"), indent=1)
    vila = np.hypot(x - 505, y - 470) < 80
    print("altura min/max %.0f / %.0f m" % (h.min(), h.max()))
    print("inclinacao vila (95%%) %.1f graus" % np.percentile(incl[vila], 95))
    for i, t in enumerate(TRILHAS):
        l = linha(t); hh = np.array([h[int(b), int(a)] for a, b in l]); g = np.degrees(np.arctan(np.abs(hh[8:] - hh[:-8]) / 8))
        print("trilha %d: %.0f m, subida maxima %.0f graus, altura minima %.1f" % (i + 1, len(l), g.max(), hh.min()))
    olho = h[my, mx] + 1.7; vis = []
    for a in range(vx - 60, vx + 61, 12):
        for b in range(vy - 60, vy + 61, 12):
            t = np.linspace(.03, .97, 200); alt = olho + (h[b, a] + 5 - olho) * t
            vis.append(bool((h[(my + (b - my) * t).astype(int), (mx + (a - mx) * t).astype(int)] < alt).all()))
    print("telhados da vila vistos do morro: %.0f%%" % (100 * np.mean(vis)))
    print("rio desce:", bool((np.diff(hr) <= 1e-6).all()), "lago", round(nivel_lago, 1))
