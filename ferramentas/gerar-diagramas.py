#!/usr/bin/env python3
"""Gera os 3 diagramas conceituais do ENSO (SVG) em public/assets/images/. Ilustrações conceituais, não dados."""
import pathlib
O=pathlib.Path(__file__).resolve().parent.parent/"public/assets/images"
def arrow(x1,x2,y,w,op=1):
    return f'<path d="M{x1} {y}H{x2+8}" stroke="#073B4C" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/><path d="M{x2+14} {y-9}L{x2} {y}L{x2+14} {y+9}" fill="none" stroke="#073B4C" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
def cloud(x,y,s=1,rain=False):
    c=f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><ellipse cx="0" cy="0" rx="44" ry="16"/><ellipse cx="-14" cy="-12" rx="24" ry="16"/><ellipse cx="16" cy="-14" rx="26" ry="18"/></g>'
    if rain: c+=''.join(f'<path d="M{x+dx*s} {y+22*s}l-5 14" stroke="#073B4C" stroke-width="2.5" stroke-linecap="round" opacity=".6"/>' for dx in(-28,-10,8,26))
    return c
def make(nome,warm_end,thermo,winds,clouds,cold_op):
    # água: superfície y 140..; termoclina curva
    t=thermo
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" role="img" aria-label="{nome}"><defs>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0f0"/><stop offset="1" stop-color="#e6f5fb"/></linearGradient>
<linearGradient id="w" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e5391f"/><stop offset=".55" stop-color="#ff9a2e"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></linearGradient>
<linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b6fa8"/><stop offset="1" stop-color="#073B4C"/></linearGradient>
<clipPath id="o"><rect x="0" y="140" width="640" height="180"/></clipPath></defs>
<rect width="640" height="140" fill="url(#sk)"/><rect y="140" width="640" height="180" fill="url(#d)"/>
<g clip-path="url(#o)"><path d="M0 140H{warm_end}V{t[1]}C{warm_end-60} {t[1]+4} 120 {t[0]-6} 0 {t[0]}Z" fill="url(#w)" opacity=".95"/>
<path d="M{640-120} 320C{640-100} 250 {640-40} 200 640 190V320Z" fill="#7fd0e8" opacity="{cold_op}"/></g>
<path d="M0 {t[0]}C120 {t[0]-6} {warm_end-60} {t[1]+4} {warm_end} {t[1]}S520 {t[2]} 640 {t[2]}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="8 6" opacity=".85"/>
<path d="M0 140H640" stroke="#fff" stroke-width="2" opacity=".6"/>
<path d="M0 120c20-18 40-30 70-30v50H0z" fill="#3d9a58"/><path d="M640 118c-18-22-42-34-72-34v56h72z" fill="#3d9a58"/>
{''.join(winds)}{''.join(clouds)}</svg>'''
    (O/f"diagrama-{nome}.svg").write_text(s,encoding="utf-8")
make("neutralidade",300,(240,215,160),[arrow(520,380,70,5),arrow(400,300,100,5,.8)],[cloud(170,72,1.1,True),cloud(250,56,.8)],.8)
make("el-nino",560,(215,205,200),[arrow(610,560,116,3,.5)],[cloud(380,76,1.1,True),cloud(470,62,.9,True),cloud(300,60,.7)],.0)
make("la-nina",210,(260,230,150),[arrow(540,360,60,7),arrow(520,340,92,7),arrow(500,320,124,7,.9)],[cloud(120,74,1.2,True),cloud(200,56,.9)],.95)
