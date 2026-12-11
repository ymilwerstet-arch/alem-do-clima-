#!/usr/bin/env python3
"""Gera public/assets/maps/brasil-regioes.svg (cinco regiões; SC como forma própria).

Uso (na raiz do projeto):
  python3 ferramentas/gerar-mapa.py                      # usa contornos APROXIMADOS embutidos (lon/lat)
  python3 ferramentas/gerar-mapa.py --geojson uf.geojson # usa a malha oficial do IBGE (nível UF)

A malha oficial (CC BY 4.0, IBGE) pode ser baixada com acesso à internet em:
  https://servicodados.ibge.gov.br/api/v3/malhas/paises/BR?formato=application/vnd.geo%2Bjson&qualidade=minima&intrarregiao=UF
Cada feature precisa de properties.codarea (código IBGE da UF, 2 dígitos). Com ela o SVG sai com
estados agrupados por região e o contorno de SC destacado. Sem ela, vale a aproximação embutida,
que é esquemática e NÃO é dado oficial (ver RECURSOS.md).
"""
import json, math, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / "public/assets/maps/brasil-regioes.svg"
W, H = 600, 640
# --- aproximação embutida: (lon, lat). Esquemática, simplificada à mão; NÃO é dado oficial. ---
# Cadeias de fronteira compartilhadas (garantem que as divisas entre regiões coincidam):
MA_W = [(-47.4,-5.8),(-47.3,-4.6),(-46.7,-2.9)]
N_CO = [(-60.4,-13.5),(-60.4,-11.7),(-60.4,-9.8),(-59.4,-9.3),(-58.0,-8.8),(-55.5,-9.4),(-52.5,-9.0),(-50.6,-9.6),(-49.8,-11.5),(-48.3,-12.3),(-46.2,-12.9)]
N_NE = [(-46.2,-12.9),(-45.9,-11.2),(-46.0,-9.0)] + MA_W + [(-46.1,-1.2)]
NE_CO = [(-46.2,-12.9),(-46.5,-15.6)]
NE_SE = [(-46.5,-15.6),(-44.5,-14.4),(-43.1,-14.9),(-42.5,-15.8),(-41.1,-17.3),(-40.6,-17.9),(-39.7,-18.1)]
CO_SE = [(-53.1,-22.65),(-52.1,-21.8),(-51.4,-20.9),(-51.0,-19.95),(-49.1,-18.4),(-47.5,-17.6),(-46.9,-16.5),(-46.5,-15.6)]
SUL_SE = [(-48.0,-25.3),(-48.5,-24.6),(-49.2,-24.0),(-50.0,-23.5),(-51.0,-22.9),(-52.2,-22.6),(-53.1,-22.65)]
CO_SUL = [(-54.6,-24.1),(-54.0,-23.4),(-53.1,-22.65)]
NORTE = [(-60.2,5.27),(-60.7,5.2),(-61.5,4.5),(-62.7,4.1),(-64.0,4.2),(-64.7,3.7),(-65.7,2.3),(-67.0,1.9),(-69.0,1.1),(-70.0,-0.3),
 (-69.4,-1.1),(-69.9,-4.2),(-72.8,-7.5),(-73.9,-7.6),(-72.8,-9.4),(-70.6,-11.0),(-68.8,-11.0),(-65.4,-9.7),(-64.9,-11.0),(-63.0,-12.3),
 (-61.5,-13.1)] + N_CO + N_NE[1:] + [(-46.8,-0.8),(-47.6,-0.6),(-48.4,-0.2),(-50.0,0.9),(-50.2,1.8),(-51.0,4.0),(-51.6,4.4),(-52.3,3.0),
 (-54.6,2.3),(-56.5,2.0),(-58.5,1.3),(-59.8,2.0),(-59.9,4.3)]
NORDESTE = [(-46.1,-1.2),(-44.4,-2.4),(-42.9,-2.7),(-41.6,-2.9),(-40.9,-2.9),(-38.5,-3.7),(-37.2,-4.9),(-35.5,-5.2),(-35.2,-6.0),(-34.8,-7.1),
 (-34.9,-8.0),(-35.7,-9.7),(-37.0,-11.0),(-38.0,-12.0),(-38.5,-13.0),(-39.0,-14.8),(-39.0,-16.4),(-39.2,-17.7),(-39.7,-18.1)] \
 + NE_SE[::-1][1:] + NE_CO[::-1][1:] + N_NE[1:-1]
CENTRO = [(-60.4,-13.5),(-60.2,-15.0),(-58.5,-16.3),(-58.3,-17.5),(-57.6,-19.0),(-57.9,-20.2),(-57.9,-22.0),(-55.7,-22.2),(-55.3,-23.9)] \
 + CO_SUL + CO_SE[1:] + NE_CO[1:] + N_CO[::-1][1:-1]
SUDESTE = CO_SE + NE_SE[1:] + [(-39.8,-19.6),(-40.3,-20.3),(-40.8,-21.0),(-41.05,-22.0),(-41.8,-22.4),(-42.0,-23.0),(-43.2,-22.9),(-44.7,-23.2),
 (-45.4,-23.8),(-46.3,-24.0),(-47.4,-24.8)] + SUL_SE
SUL = CO_SUL[:1] + [(-54.6,-25.6),(-53.7,-25.7),(-53.6,-26.9),(-54.2,-27.1),(-55.0,-27.8),(-55.8,-28.3),(-56.8,-29.3),(-57.6,-30.2),(-56.0,-30.2),
 (-55.5,-30.9),(-54.2,-31.9),(-53.4,-32.7),(-53.4,-33.7),(-52.6,-32.6),(-51.0,-30.5),(-49.7,-29.3),(-48.8,-28.5),(-48.5,-27.6),(-48.65,-26.9),
 (-48.6,-26.2),(-48.5,-25.5)] + SUL_SE + CO_SUL[::-1][1:-1]
SC = [(-53.8,-26.2),(-52.4,-26.1),(-51.1,-26.2),(-49.9,-26.3),(-48.6,-26.2),(-48.65,-26.9),(-48.5,-27.6),(-48.8,-28.5),(-49.7,-29.3),
 (-50.7,-28.2),(-52.0,-27.4),(-53.8,-27.2),(-53.6,-26.9)]
REGIOES = [("norte","Norte",NORTE),("nordeste","Nordeste",NORDESTE),("centro-oeste","Centro-Oeste",CENTRO),("sudeste","Sudeste",SUDESTE),("sul","Sul",SUL)]
UF_REGIAO = {11:"norte",12:"norte",13:"norte",14:"norte",15:"norte",16:"norte",17:"norte",21:"nordeste",22:"nordeste",23:"nordeste",24:"nordeste",
 25:"nordeste",26:"nordeste",27:"nordeste",28:"nordeste",29:"nordeste",31:"sudeste",32:"sudeste",33:"sudeste",35:"sudeste",41:"sul",42:"sul",
 43:"sul",50:"centro-oeste",51:"centro-oeste",52:"centro-oeste",53:"centro-oeste"}
BBOX = (-74.2, 5.5, -33.9, -34.0)
def proj(lon, lat):
    k = math.cos(math.radians(15)); x0, y0, x1, y1 = BBOX
    sx = (W - 20) / ((x1 - x0) * k); sy = (H - 20) / (y0 - y1); s = min(sx, sy)
    return 10 + (lon - x0) * k * s, 10 + (y0 - lat) * s
def path(ring): return "M" + "L".join("%.1f %.1f" % proj(*p) for p in ring) + "Z"
def from_geojson(fn):
    gj = json.load(open(fn, encoding="utf-8")); out = {r: [] for r, _, _ in REGIOES}; sc = []
    for f in gj["features"]:
        cod = int(f["properties"]["codarea"]); g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = "".join(path(poly[0]) for poly in polys)
        (sc if cod == 42 else out[UF_REGIAO[cod]]).append(d)
    return out, sc
def build():
    if "--geojson" in sys.argv:
        ds, sc = from_geojson(sys.argv[sys.argv.index("--geojson") + 1]); fonte = "malha oficial IBGE (UF)"
        paths = {r: " ".join(v) for r, v in ds.items()}; sc_d = " ".join(sc)
    else:
        paths = {r: path(pts) for r, _, pts in REGIOES}; sc_d = path(SC); fonte = "aproximacao esquematica propria"
    g = "".join('<path id="svg-%s" class="reg" data-regiao="%s" d="%s"/>' % (r, r, paths[r]) for r, _, _ in REGIOES)
    labels = {"norte": (-62, -4), "nordeste": (-41.5, -8), "centro-oeste": (-54.5, -15.5), "sudeste": (-45.5, -20.5), "sul": (-54.2, -30.2)}
    t = "".join('<text class="rot" x="%.0f" y="%.0f" text-anchor="middle">%s</text>' % (*proj(*labels[r]), n) for r, n, _ in REGIOES)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-labelledby="mt">'
           '<title id="mt">Mapa esquemático do Brasil com as cinco regiões</title><!-- fonte: %s -->'
           '<g class="regs">%s</g><path id="svg-sc" class="sc" d="%s"/><g class="rots" aria-hidden="true">%s</g></svg>') % (W, H, fonte, g, sc_d, t)
    OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(svg, encoding="utf-8"); print("ok", OUT, len(svg), "bytes;", fonte)
def teaser():
    paths = "".join('<path d="%s"/>' % path(pts) for _, _, pts in REGIOES)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"><g fill="#9ad8d3" stroke="#0b5460" stroke-width="5" stroke-linejoin="round">%s</g>'
           '<path d="%s" fill="#073B4C" stroke="#fff" stroke-width="4"/></svg>') % (W, H, paths, path(SC))
    (R / "public/assets/images/mapa-teaser.svg").write_text(svg, encoding="utf-8")
if __name__ == "__main__": build(); teaser()
