#!/usr/bin/env python3
"""Gabinete do NAS: Mini-ITX em pé, 2 HDs de 3,5", 1 SSD de 2,5" e ventoinha de 92 mm.

Desenho próprio. O visual (moldura arredondada com frisos, grade frontal em
espinha de peixe e tampas laterais com parafusos nos cantos) segue a ideia do
gabinete do vídeo de referência, mas nenhuma medida ou peça vem daquele modelo.

Uso:
    python cad/gabinete.py            # gera cad/stl/*.stl e confere colisões
    python cad/gabinete.py --montado  # também salva cad/stl/montagem.stl (conferência)

Eixos (mm), com o gabinete em pé e visto de frente:
    X = largura (esquerda -> direita), Y = profundidade (frente -> trás), Z = altura.
Lado esquerdo: HDs e SSD. Lado direito: placa-mãe, com os componentes virados para
a tampa da direita. A traseira tem o recorte do espelho de I/O.
"""
from __future__ import annotations

import argparse
import math
import struct
import sys
from pathlib import Path

import numpy as np
import manifold3d as mf

M, CS = mf.Manifold, mf.CrossSection
SEG = 40  # segmentos por círculo

# ---------------------------------------------------------------- parâmetros
# Externo
W, D, H = 138.0, 214.0, 192.0
PAREDE = 3.0
R_ARESTA = 10.0          # arestas no sentido da profundidade (contorno visto de frente)
R_FACE = 4.0             # contorno da frente e da traseira
SPLIT_Y = D / 2          # divisão entre casca da frente e casca de trás

# Frisos da casca (visual)
FRISO_PASSO, FRISO_LARG, FRISO_PROF = 3.0, 1.2, 0.6
# Frisos das tampas laterais
TAMPA_PASSO, TAMPA_LARG, TAMPA_PROF = 3.0, 1.4, 0.8

# Rebaixo das tampas laterais e aba de apoio
TAMPA_ESP = 3.0
REB_Y, REB_Z = 8.0, 10.0           # início do rebaixo (a partir das bordas)
ABA = 6.0                          # largura da aba de apoio
FOLGA = 0.2                        # folga de encaixe por lado

# Insertos e parafusos
INS_D, INS_P = 4.0, 6.8            # furo para inserto M3 x 6 (diâmetro externo 4,5)
M3_LIVRE, M3_CAB = 3.4, 6.6        # furo passante e cabeça escareada
TAMPA_PARAF = [(13.0, 15.0), (D - 13.0, 15.0), (13.0, H - 15.0), (D - 13.0, H - 15.0)]  # (Y, Z)

# Blocos de canto (recebem os insertos das tampas e da grade)
BLOCO_X = (3.0, 13.5)              # a partir da face externa
BLOCO_Y = 22.0                     # profundidade a partir da frente/traseira
BLOCO_Z = 24.0                     # altura a partir do piso/teto
GRADE_PARAF_Y = 11.0               # parafusos da grade: entram pela aba lateral, sob a tampa
GRADE_PARAF_Z = [40.0, 162.0]

# Janela frontal e grade
JANELA = 14.0                      # margem da janela a partir das bordas
GRADE_ESP = 3.0
GRADE_RASGO, GRADE_PASSO = 1.6, 3.2
BOTAO_D, BOTAO_X, BOTAO_Z = 12.2, 95.0, 35.0      # botão metálico de 12 mm

# Ventoinha 92 x 92 x 25 presa atrás da grade
FAN, FAN_ESP, FAN_FURO = 92.0, 25.0, 82.5
FAN_X0, FAN_Z0 = 12.0, 60.0
FAN_BOSS = 5.0                     # altura das torres da ventoinha na grade

# HDs de 3,5" (SFF-8301): 147 x 101,6 x 26,1; furos laterais a 6,35 da face inferior
HD_C, HD_L, HD_E = 147.0, 101.6, 26.1
HD1_X0, HD_VAO = 6.5, 7.0          # HD1 encostado à esquerda; vão de ar entre os dois
HD_Y0 = 37.0                       # frente dos HDs (conectores para trás)
HD_Z0 = 81.4
TRILHO_INF = (77.0, 81.0)
TRILHO_SUP = (HD_Z0 + HD_L + 0.4, HD_Z0 + HD_L + 0.4 + 5.0)
TRILHO_X0 = 8.0

# Bandeja (placa vertical entre HDs e placa-mãe)
BAND_VAO = 3.0                     # entre HD2 e a bandeja
BAND_ESP = 4.0
STANDOFF = 6.0                     # espaçador de latão M3 x 6
PCB = 1.6
COMP_ALT = 52.0                    # altura livre acima da placa (cooler + PicoPSU)

# SSD de 2,5" (SFF-8201): 100 x 69,85 x 7; furos inferiores 76,6 x 61,72
SSD_C, SSD_L, SSD_E = 100.0, 69.85, 7.0
SSD_Y0, SSD_Z0 = 64.0, 5.0

# Mini-ITX: furos a partir do furo C (vista do lado dos componentes, I/O em cima)
# C (0, 0); F (154,94, 22,86); H (0, 156,82); J (154,94, 156,82).
# Furo C fica a 6,35 mm da borda esquerda e 10,16 mm da borda do I/O.
ITX = 170.0
ITX_FUROS = [(0.0, 0.0), (154.94, 22.86), (0.0, 156.82), (154.94, 156.82)]
IO_LARG, IO_ALT = 158.75, 44.45    # abertura padrão do espelho de I/O
IO_ABAIXO = 2.24                   # borda da abertura abaixo do topo da placa
IO_OFFSET_Z = 0.0                  # ajuste fino, se a sua placa pedir
IO_PAREDE = 1.2                    # parede afinada em volta do I/O (o espelho metálico encaixa)

# Traseira
DC_D, DC_X, DC_Z = 11.5, 35.0, 40.0                 # jack DC de painel
VENT_X, VENT_Z = (9.0, 58.0), (90.0, 165.0)

# ---------------------------------------------------------------- derivados
HD2_X0 = HD1_X0 + HD_E + HD_VAO
BAND_X0 = HD2_X0 + HD_E + BAND_VAO
BAND_X1 = BAND_X0 + BAND_ESP
PCB_X0 = BAND_X1 + STANDOFF
PCB_X1 = PCB_X0 + PCB
ITX_Y1 = D - PAREDE - 2.0          # borda do I/O da placa
ITX_Y0 = ITX_Y1 - ITX
ITX_Z0 = (H - ITX) / 2
ITX_Z1 = ITX_Z0 + ITX
IO_X0 = PCB_X1 - IO_ABAIXO
IO_ZC = (ITX_Z0 + ITX_Z1) / 2 + IO_OFFSET_Z
BAND_Y0 = HD_Y0 - 1.0
INT = (PAREDE, W - PAREDE)         # interior em X


def furo_itx(u: float, v: float) -> tuple[float, float]:
    """Coordenada (Y, Z) de um furo da placa a partir de (u, v) do desenho padrão."""
    return ITX_Y1 - (v + 10.16), ITX_Z1 - (u + 6.35)


ITX_YZ = [furo_itx(u, v) for u, v in ITX_FUROS]


# ---------------------------------------------------------------- ajudantes
def caixa(x0, x1, y0, y1, z0, z1) -> M:
    return M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def ret_arred(a0, a1, b0, b1, r) -> CS:
    r = max(0.0, min(r, (a1 - a0) / 2 - 1e-3, (b1 - b0) / 2 - 1e-3))
    if r <= 0:
        return CS.square((a1 - a0, b1 - b0)).translate((a0, b0))
    return CS.square((a1 - a0 - 2 * r, b1 - b0 - 2 * r)).translate((a0 + r, b0 + r)).offset(
        r, mf.JoinType.Round, quality=SEG)


def ext_xz(cs: CS, y0: float, y1: float) -> M:
    """Seção no plano (X, Z) extrudada de y0 a y1."""
    return M.extrude(cs, y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def ext_yz(cs: CS, x0: float, x1: float) -> M:
    """Seção no plano (Y, Z) extrudada de x0 a x1."""
    m = M.extrude(cs, x1 - x0)
    return m.transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=float))


def ext_xy(cs: CS, z0: float, z1: float) -> M:
    return M.extrude(cs, z1 - z0).translate((0, 0, z0))


def cil(eixo: str, centro, r: float, a0: float, a1: float, seg: int = SEG) -> M:
    """Cilindro no eixo dado; a0..a1 é a extensão nesse eixo; centro são as outras duas."""
    c = M.cylinder(a1 - a0, r, quality=seg)
    if eixo == "z":
        return c.translate((centro[0], centro[1], a0))
    if eixo == "y":   # centro = (x, z)
        return c.rotate((-90, 0, 0)).translate((centro[0], a0, centro[1]))
    c = c.rotate((0, 90, 0))   # eixo x, centro = (y, z)
    return c.translate((a0, centro[0], centro[1]))


def escareado(eixo: str, centro, face: float, sentido: int, prof: float) -> M:
    """Furo M3 escareado a partir de 'face', entrando no sentido +1/-1 do eixo."""
    a0, a1 = sorted((face - sentido * 0.5, face + sentido * prof))
    furo = cil(eixo, centro, M3_LIVRE / 2, a0, a1)
    h = (M3_CAB - M3_LIVRE) / 2 + 0.3
    cone = M.cylinder(h + 0.5, M3_CAB / 2 + 0.5 * 1.0, M3_LIVRE / 2 - 0.3 * 1.0, quality=SEG)
    # cone com a base larga na face
    if eixo == "z":
        cone = cone if sentido > 0 else cone.mirror((0, 0, 1))
        cone = cone.translate((centro[0], centro[1], face - sentido * 0.5))
    elif eixo == "y":
        cone = cone.rotate((-90, 0, 0)) if sentido > 0 else cone.rotate((90, 0, 0))
        cone = cone.translate((centro[0], face - sentido * 0.5, centro[1]))
    else:
        cone = cone.rotate((0, 90, 0)) if sentido > 0 else cone.rotate((0, -90, 0))
        cone = cone.translate((face - sentido * 0.5, centro[0], centro[1]))
    return furo + cone


def inserto(eixo: str, centro, face: float, sentido: int) -> M:
    a0, a1 = sorted((face - sentido * 0.5, face + sentido * INS_P))
    return cil(eixo, centro, INS_D / 2, a0, a1)


def uniao(partes: list[M]) -> M:
    partes = [p for p in partes if p is not None]
    return M.batch_boolean(partes, mf.OpType.Add) if len(partes) > 1 else partes[0]


# ---------------------------------------------------------------- casca
def corpo(ins: float = 0.0) -> M:
    """Corpo externo arredondado; 'ins' recua todas as faces (para os frisos)."""
    rf = R_FACE - ins
    fatias = []
    for k in range(7):
        t = (math.pi / 2) * k / 6
        s = rf * (1 - math.cos(t))
        y0 = rf * (1 - math.sin(t))
        e = ins + s
        perfil = ret_arred(e, W - e, e, H - e, R_ARESTA - e)
        fatias.append(ext_xz(perfil, ins + y0, D - ins - y0))
    return M.batch_hull(fatias)


def casca_inteira() -> M:
    ext = corpo()
    cav = ext_xz(ret_arred(PAREDE, W - PAREDE, PAREDE, H - PAREDE, R_ARESTA - PAREDE),
                 PAREDE, D - PAREDE)
    c = ext - cav

    # frisos: fatias finas em X cortando a pele externa (topo, fundo e cantos arredondados)
    pele = ext - corpo(FRISO_PROF)
    fatias = []
    x = PAREDE + FRISO_PASSO / 2
    while x < W - PAREDE:
        fatias.append(caixa(x - FRISO_LARG / 2, x + FRISO_LARG / 2, 5.0, D - 5.0, -1, H + 1))
        x += FRISO_PASSO
    c = c - (pele ^ uniao(fatias))

    # rebaixo das tampas laterais e abas de apoio
    for xa, xb, xc, xd in ((-1, TAMPA_ESP, TAMPA_ESP, TAMPA_ESP + ABA - TAMPA_ESP),
                           (W - TAMPA_ESP, W + 1, W - TAMPA_ESP - (ABA - TAMPA_ESP), W - TAMPA_ESP)):
        c = c - caixa(xa, xb, REB_Y, D - REB_Y, REB_Z, H - REB_Z)
        aba = caixa(xc, xd, REB_Y, D - REB_Y, REB_Z, H - REB_Z) - caixa(
            xc - 1, xd + 1, REB_Y + ABA, D - REB_Y - ABA, REB_Z + ABA, H - REB_Z - ABA)
        c = c + aba

    # blocos de canto
    blocos = []
    for x0, x1 in (BLOCO_X, (W - BLOCO_X[1], W - BLOCO_X[0])):
        for y0, y1 in ((PAREDE - 0.5, BLOCO_Y), (D - BLOCO_Y, D - PAREDE + 0.5)):
            for z0, z1 in ((PAREDE - 0.5, BLOCO_Z), (H - BLOCO_Z, H - PAREDE + 0.5)):
                blocos.append(caixa(x0, x1, y0, y1, z0, z1))
    c = c + uniao(blocos)

    # insertos das tampas laterais (eixo X)
    furos = []
    for (y, z) in TAMPA_PARAF:
        furos.append(inserto("x", (y, z), TAMPA_ESP, +1))
        furos.append(inserto("x", (y, z), W - TAMPA_ESP, -1))
    # parafusos da grade: escareados na aba lateral (ficam sob a tampa)
    for zg in GRADE_PARAF_Z:
        furos.append(escareado("x", (GRADE_PARAF_Y, zg), TAMPA_ESP, +1, ABA - TAMPA_ESP + 1))
        furos.append(escareado("x", (GRADE_PARAF_Y, zg), W - TAMPA_ESP, -1, ABA - TAMPA_ESP + 1))
    c = c - uniao(furos)

    # janela frontal
    c = c - ext_xz(ret_arred(JANELA, W - JANELA, JANELA, H - JANELA, 4.0), -1, PAREDE + 0.5)

    # traseira: I/O com parede afinada, jack DC, ventilação
    io = ret_arred(IO_X0, IO_X0 + IO_ALT + 0.3, IO_ZC - (IO_LARG + 0.3) / 2,
                   IO_ZC + (IO_LARG + 0.3) / 2, 0.5)
    c = c - ext_xz(io, D - PAREDE - 1, D + 1)
    bolso = ret_arred(IO_X0 - 4, IO_X0 + IO_ALT + 4, IO_ZC - IO_LARG / 2 - 4,
                      IO_ZC + IO_LARG / 2 + 4, 2.0)
    c = c - ext_xz(bolso, D - PAREDE - 1, D - IO_PAREDE)
    c = c - cil("y", (DC_X, DC_Z), DC_D / 2, D - PAREDE - 1, D + 1)
    rasgos = []
    x = VENT_X[0]
    while x + 2.5 <= VENT_X[1]:
        rasgos.append(ret_arred(x, x + 2.5, VENT_Z[0], VENT_Z[1], 1.2))
        x += 5.0
    c = c - ext_xz(CS.batch_boolean(rasgos, mf.OpType.Add), D - PAREDE - 1, D + 1)

    # parafusos da bandeja: fundo (4) e traseira (2)
    xb = BAND_X0 - 6.35
    for yb in BAND_TAB_Y:
        c = c - escareado("z", (xb, yb), 0.0, +1, PAREDE + 1)
    for zb in BAND_TRAS_Z:
        c = c - escareado("y", (BAND_X0 - 4.0, zb), D, -1, PAREDE + 1)

    # pés de borracha (rebaixo de 0,8 mm)
    for xp in (20.0, W - 20.0):
        for yp in (25.0, D - 25.0):
            c = c - cil("z", (xp, yp), 5.5, -1, 0.8)
    return c


# pinos de alinhamento entre as duas cascas
PINOS = [(30.0, "inf"), (105.0, "inf"), (105.0, "sup")]


def bloco_pino(x: float, lado: str) -> M:
    """Bloco do pino, com rampas de 45° nos dois lados para imprimir sem suporte."""
    z0, z1 = (PAREDE - 0.5, PAREDE + 6) if lado == "inf" else (H - PAREDE - 6, H - PAREDE + 0.5)
    alt = z1 - z0
    zp = (z0, z0 + 0.2) if lado == "inf" else (z1 - 0.2, z1)
    return M.batch_hull([caixa(x - 5, x + 5, SPLIT_Y - 6, SPLIT_Y + 6, z0, z1),
                         caixa(x - 5, x + 5, SPLIT_Y - 6 - alt, SPLIT_Y + 6 + alt, *zp)])


def cascas() -> tuple[M, M]:
    c = casca_inteira() + uniao([bloco_pino(x, l) for x, l in PINOS])
    frente = c ^ caixa(-1, W + 1, -1, SPLIT_Y, -1, H + 1)
    tras = c ^ caixa(-1, W + 1, SPLIT_Y, D + 1, -1, H + 1)
    for x, lado in PINOS:
        zc = PAREDE + 3 if lado == "inf" else H - PAREDE - 3
        frente = frente + cil("y", (x, zc), 2.0, SPLIT_Y - 0.5, SPLIT_Y + 5.0)
        tras = tras - cil("y", (x, zc), 2.2, SPLIT_Y - 0.5, SPLIT_Y + 6.0)
    return frente, tras


# ---------------------------------------------------------------- tampas laterais
def tampa(lado: str) -> M:
    y0, y1 = REB_Y + FOLGA, D - REB_Y - FOLGA
    z0, z1 = REB_Z + FOLGA, H - REB_Z - FOLGA
    p = ext_yz(ret_arred(y0, y1, z0, z1, 2.0), 0.0, TAMPA_ESP)   # face externa em X = 0
    # frisos verticais na face externa; na tampa da direita viram rasgos de ventilação
    frisos, rasgos = [], []
    y = 16.0
    while y <= D - 16.0:
        frisos.append(ret_arred(y - TAMPA_LARG / 2, y + TAMPA_LARG / 2, 20.0, H - 20.0, 0.6))
        if lado == "dir" and 45.0 <= y <= D - 45.0:
            rasgos.append(ret_arred(y - TAMPA_LARG / 2, y + TAMPA_LARG / 2, 35.0, H - 35.0, 0.6))
        y += TAMPA_PASSO
    p = p - ext_yz(CS.batch_boolean(frisos, mf.OpType.Add), -1.0, TAMPA_PROF)
    if rasgos:
        p = p - ext_yz(CS.batch_boolean(rasgos, mf.OpType.Add), -1.0, TAMPA_ESP + 1)
    for (yy, zz) in TAMPA_PARAF:
        p = p - escareado("x", (yy, zz), 0.0, +1, TAMPA_ESP + 1)
    if lado == "dir":   # espelha para o lado direito (face externa em X = W)
        p = p.mirror((1, 0, 0)).translate((W, 0, 0))
    return p


# ---------------------------------------------------------------- grade frontal
def grade() -> M:
    y0, y1 = PAREDE, PAREDE + GRADE_ESP
    x0, x1, z0, z1 = 6.0, W - 6.0, 6.0, H - 6.0
    perfil = ret_arred(x0, x1, z0, z1, 3.0)
    # recortes para os blocos de canto
    bx = BLOCO_X[1] + 0.3
    for xa, xb in ((0, bx), (W - bx, W)):
        for za, zb in ((0, BLOCO_Z + 0.5), (H - BLOCO_Z - 0.5, H)):
            perfil = perfil - CS.square((xb - xa, zb - za)).translate((xa, za))
    g = ext_xz(perfil, y0, y1)

    # espinha de peixe dentro da janela
    cx = W / 2
    jan = (JANELA + 1, W - JANELA - 1, JANELA + 1, H - JANELA - 1)
    meia_esq = CS.square((cx - 1.2 - jan[0], jan[3] - jan[2])).translate((jan[0], jan[2]))
    meia_dir = CS.square((jan[1] - cx - 1.2, jan[3] - jan[2])).translate((cx + 1.2, jan[2]))
    linhas_e, linhas_d = [], []
    passo = GRADE_PASSO * math.sqrt(2)
    k = -80
    while k < 80:
        base = CS.square((420, GRADE_RASGO), center=True)
        linhas_e.append(base.rotate(45).translate((cx + k * passo, H / 2)))
        linhas_d.append(base.rotate(-45).translate((cx + k * passo, H / 2)))
        k += 1
    padrao = (CS.batch_boolean(linhas_e, mf.OpType.Add) ^ meia_esq) + (
        CS.batch_boolean(linhas_d, mf.OpType.Add) ^ meia_dir)
    # áreas cheias: botão e torres da ventoinha
    cheio = [CS.circle(10.0, SEG).translate((BOTAO_X, BOTAO_Z))]
    for fx, fz in fan_furos():
        cheio.append(CS.circle(6.0, SEG).translate((fx, fz)))
    padrao = padrao - CS.batch_boolean(cheio, mf.OpType.Add)
    g = g - ext_xz(padrao, y0 - 1, y1 + 1)

    # botão
    g = g - cil("y", (BOTAO_X, BOTAO_Z), BOTAO_D / 2, y0 - 1, y1 + 1)
    # torres da ventoinha com inserto
    torres = [cil("y", (fx, fz), 4.0, y1 - 0.5, y1 + FAN_BOSS) for fx, fz in fan_furos()]
    g = g + uniao(torres)
    for fx, fz in fan_furos():
        g = g - inserto("y", (fx, fz), y1 + FAN_BOSS, -1)

    # orelhas junto às abas laterais, com inserto no eixo X (parafuso vem de fora, sob a tampa)
    xi = PAREDE + ABA - TAMPA_ESP + 0.3          # face interna da aba + folga
    orelhas, furos = [], []
    for zg in GRADE_PARAF_Z:
        orelhas.append(caixa(xi, xi + 7.7, y0, GRADE_PARAF_Y + 3.5, zg - 4.5, zg + 4.5))
        orelhas.append(caixa(W - xi - 7.7, W - xi, y0, GRADE_PARAF_Y + 3.5, zg - 4.5, zg + 4.5))
        furos.append(inserto("x", (GRADE_PARAF_Y, zg), xi, +1))
        furos.append(inserto("x", (GRADE_PARAF_Y, zg), W - xi, -1))
    return g + uniao(orelhas) - uniao(furos)


def fan_furos():
    m = (FAN - FAN_FURO) / 2
    return [(FAN_X0 + m, FAN_Z0 + m), (FAN_X0 + FAN - m, FAN_Z0 + m),
            (FAN_X0 + m, FAN_Z0 + FAN - m), (FAN_X0 + FAN - m, FAN_Z0 + FAN - m)]


# ---------------------------------------------------------------- bandeja
BAND_TAB_Y = [44.0, 56.0, 176.0, 204.0]
PASSAGENS = [(180.0, 192.0, 86.0, 165.0),   # cabos dos HDs (atrás dos conectores)
             (166.0, 178.0, 28.0, 65.0)]    # cabos do SSD
BAND_TRAS_Z = [40.0, 150.0]


def bandeja() -> M:
    y1 = D - PAREDE
    b = caixa(BAND_X0, BAND_X1, BAND_Y0, y1, PAREDE + 0.2, H - PAREDE - 0.2)

    # trilhos dos HDs, com rasgos longos (qualquer posição de furo lateral serve)
    trilhos = [caixa(TRILHO_X0, BAND_X0 + 0.5, HD_Y0, HD_Y0 + HD_C, *TRILHO_INF),
               caixa(TRILHO_X0, BAND_X0 + 0.5, HD_Y0, HD_Y0 + HD_C, *TRILHO_SUP)]
    # mãos-francesas sob o trilho inferior (fora da área do SSD)
    for yg in (HD_Y0 + 2, HD_Y0 + HD_C - 5):
        tri = CS([[(BAND_X0 + 0.5, TRILHO_INF[0]), (BAND_X0 - 16, TRILHO_INF[0]),
                   (BAND_X0 + 0.5, TRILHO_INF[0] - 16)]])
        trilhos.append(ext_xz(tri, yg, yg + 3))
    b = b + uniao(trilhos)
    rasgos = []
    for hx in (HD1_X0 + HD_E - 6.35, HD2_X0 + HD_E - 6.35):
        cs = ret_arred(hx - 1.8, hx + 1.8, HD_Y0 + 24, HD_Y0 + 136, 1.8)
        cab = ret_arred(hx - 3.7, hx + 3.7, HD_Y0 + 22, HD_Y0 + 138, 3.7)
        rasgos.append(ext_xy(cs, TRILHO_INF[0] - 1, TRILHO_SUP[1] + 1))
        rasgos.append(ext_xy(cab, TRILHO_INF[0] - 1, TRILHO_INF[0] + 1.5))   # cabeça embaixo
        rasgos.append(ext_xy(cab, TRILHO_SUP[0] + 2.5, TRILHO_SUP[1] + 1))   # cabeça em cima
    b = b - uniao(rasgos)

    # abas do fundo com inserto (parafuso por baixo da casca)
    abas = [caixa(BAND_X0 - 12.7, BAND_X0 + 0.5, 38.0, 62.0, PAREDE + 0.2, PAREDE + 8.2),
            caixa(BAND_X0 - 12.7, BAND_X0 + 0.5, 170.0, 182.0, PAREDE + 0.2, PAREDE + 8.2),
            caixa(BAND_X0 - 12.7, BAND_X0 + 0.5, 198.0, y1, PAREDE + 0.2, PAREDE + 8.2)]
    # nervuras traseiras com inserto (parafuso pela traseira)
    for zb in BAND_TRAS_Z:
        abas.append(caixa(BAND_X0 - 8.0, BAND_X0 + 0.5, y1 - 8.0, y1, zb - 20, zb + 20))
    b = b + uniao(abas)
    furos = [inserto("z", (BAND_X0 - 6.35, yb), PAREDE + 0.2, +1) for yb in BAND_TAB_Y]
    furos += [inserto("y", (BAND_X0 - 4.0, zb), y1, -1) for zb in BAND_TRAS_Z]

    # furos da placa-mãe: passante + sextavado para porca M3 do lado dos HDs
    for (yy, zz) in ITX_YZ:
        furos.append(cil("x", (yy, zz), M3_LIVRE / 2, BAND_X0 - 1, BAND_X1 + 1))
        furos.append(cil("x", (yy, zz), 5.7 / math.sqrt(3) + 0.15, BAND_X0 - 1, BAND_X0 + 2.6, 6))
    # SSD: rasgos para os 4 furos inferiores (parafusos pelo lado da placa)
    for ys in (SSD_Y0 + 14.0, SSD_Y0 + 14.0 + 76.6):
        for zs in (SSD_Z0 + (SSD_L - 61.72) / 2, SSD_Z0 + SSD_L - (SSD_L - 61.72) / 2):
            furos.append(ext_yz(ret_arred(ys - 4 - 1.7, ys + 4 + 1.7, zs - 1.7, zs + 1.7, 1.7),
                                BAND_X0 - 1, BAND_X1 + 1))
    # passagens de cabos
    for (ya, yb, za, zb) in PASSAGENS:
        furos.append(ext_yz(ret_arred(ya, yb, za, zb, 4.0), BAND_X0 - 1, BAND_X1 + 1))
    return b - uniao(furos)


# ---------------------------------------------------------------- componentes (só conferência)
def componentes() -> dict[str, M]:
    c = {
        "HD1": caixa(HD1_X0, HD1_X0 + HD_E, HD_Y0, HD_Y0 + HD_C, HD_Z0, HD_Z0 + HD_L),
        "HD2": caixa(HD2_X0, HD2_X0 + HD_E, HD_Y0, HD_Y0 + HD_C, HD_Z0, HD_Z0 + HD_L),
        "conectores HD1": caixa(HD1_X0 + HD_E - 12, HD1_X0 + HD_E, HD_Y0 + HD_C, HD_Y0 + HD_C + 12,
                                HD_Z0 + 5, HD_Z0 + 60),
        "conectores HD2": caixa(HD2_X0 + HD_E - 12, HD2_X0 + HD_E, HD_Y0 + HD_C, HD_Y0 + HD_C + 12,
                                HD_Z0 + 5, HD_Z0 + 60),
        "SSD": caixa(BAND_X0 - SSD_E, BAND_X0, SSD_Y0, SSD_Y0 + SSD_C, SSD_Z0, SSD_Z0 + SSD_L),
        "placa-mãe": caixa(PCB_X0, PCB_X1, ITX_Y0, ITX_Y1, ITX_Z0, ITX_Z1),
        # componentes altos (cooler, PicoPSU): fora dos 20 mm junto ao I/O, onde só há portas
        "cooler/PicoPSU (52 mm)": caixa(PCB_X1, PCB_X1 + COMP_ALT, ITX_Y0 + 6, ITX_Y1 - 20,
                                        ITX_Z0 + 6, ITX_Z1 - 6),
        "portas de I/O": caixa(PCB_X1, PCB_X1 + 42.0, ITX_Y1 - 30, D + 0.5,
                               IO_ZC - IO_LARG / 2 + 1, IO_ZC + IO_LARG / 2 - 1),
        "ventoinha": caixa(FAN_X0, FAN_X0 + FAN, PAREDE + GRADE_ESP + FAN_BOSS,
                           PAREDE + GRADE_ESP + FAN_BOSS + FAN_ESP, FAN_Z0, FAN_Z0 + FAN),
        "botão": cil("y", (BOTAO_X, BOTAO_Z), 8.0, PAREDE + GRADE_ESP, 32.0),
        "jack DC": cil("y", (DC_X, DC_Z), 7.0, D - PAREDE - 15, D - PAREDE),
    }
    for i, (yy, zz) in enumerate(ITX_YZ):
        c[f"espaçador {i + 1}"] = cil("x", (yy, zz), 3.2, BAND_X1, PCB_X0)
    return c


# ---------------------------------------------------------------- saída
def salvar_stl(m: M, caminho: Path) -> None:
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties, dtype=np.float32)[:, :3]
    t = np.asarray(mesh.tri_verts, dtype=np.int64)
    tri = v[t]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    dados = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    dados["n"], dados["v"] = n, tri
    with open(caminho, "wb") as f:
        f.write(b"homelab-nas gabinete".ljust(80, b" "))
        f.write(struct.pack("<I", len(t)))
        f.write(dados.tobytes())


def para_impressao(nome: str, m: M) -> M:
    """Gira cada peça para a orientação de impressão e apoia na mesa."""
    giro = {
        "casca-frente": (90, 0, 0),     # face da frente na mesa
        "casca-tras": (-90, 0, 0),      # face de trás na mesa
        "tampa-esquerda": (0, 90, 0),   # face interna na mesa, frisos para cima
        "tampa-direita": (0, -90, 0),
        "grade-frontal": (90, 0, 0),    # face visível na mesa
        "bandeja": (0, 90, 0),          # lado da placa-mãe na mesa
    }[nome]
    m = m.rotate(giro)
    (x0, y0, z0, x1, y1, z1) = m.bounding_box()
    return m.translate((-(x0 + x1) / 2, -(y0 + y1) / 2, -z0))


MESA = (220.0, 220.0, 240.0)   # Creality Ender-3 V3 KE


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--saida", type=Path, default=Path(__file__).with_name("stl"))
    ap.add_argument("--montado", action="store_true", help="salva também a montagem para conferência")
    a = ap.parse_args()
    a.saida.mkdir(parents=True, exist_ok=True)

    frente, tras = cascas()
    pecas = {
        "casca-frente": frente,
        "casca-tras": tras,
        "tampa-esquerda": tampa("esq"),
        "tampa-direita": tampa("dir"),
        "grade-frontal": grade(),
        "bandeja": bandeja(),
    }

    print(f"Gabinete: {W:.0f} x {D:.0f} x {H:.0f} mm (L x P x A), {W * D * H / 1e6:.1f} L")
    print(f"Placa: PCB em X {PCB_X0:.1f}-{PCB_X1:.1f}; altura livre acima da placa até a tampa: "
          f"{W - TAMPA_ESP - PCB_X1:.1f} mm (no meio) / {W - 2 * TAMPA_ESP - PCB_X1:.1f} mm "
          f"(junto às bordas da tampa)")
    ok = True
    print("\nPeças (orientação de impressão) — mesa da Ender-3 V3 KE: 220 x 220 x 240 mm")
    for nome, m in pecas.items():
        p = para_impressao(nome, m)
        x0, y0, z0, x1, y1, z1 = p.bounding_box()
        tam = (x1 - x0, y1 - y0, z1 - z0)
        cabe = all(t <= l for t, l in zip(tam, MESA))
        ok &= cabe
        print(f"  {nome:15s} {tam[0]:6.1f} x {tam[1]:6.1f} x {tam[2]:6.1f}  "
              f"{m.volume() / 1000:6.1f} cm³  {'cabe' if cabe else 'NÃO CABE'}")
        salvar_stl(p, a.saida / f"{nome}.stl")

    print("\nColisões entre componentes e peças impressas (volume em mm³):")
    comp = componentes()
    for cn, cm in comp.items():
        for pn, pm in pecas.items():
            v = (cm ^ pm).volume()
            if v > 1.0:
                ok = False
                print(f"  COLISÃO  {cn} x {pn}: {v:.1f}")
    nomes = list(pecas)
    for i in range(len(nomes)):
        for j in range(i + 1, len(nomes)):
            v = (pecas[nomes[i]] ^ pecas[nomes[j]]).volume()
            if v > 1.0:
                ok = False
                print(f"  COLISÃO  {nomes[i]} x {nomes[j]}: {v:.1f}")
    print("  nenhuma" if ok else "")

    print("\nMaterial em volta dos furos da placa-mãe na bandeja:")
    b = pecas["bandeja"]
    for i, (yy, zz) in enumerate(ITX_YZ):
        anel = cil("x", (yy, zz), 6.0, BAND_X0 + 2.7, BAND_X1) - cil("x", (yy, zz), 2.0, BAND_X0, BAND_X1 + 1)
        frac = (anel ^ b).volume() / anel.volume()
        ok &= frac > 0.99
        print(f"  furo {'CFHJ'[i]} (Y {yy:.1f}, Z {zz:.1f}): {100 * frac:.0f}% {'ok' if frac > 0.99 else 'FALTA MATERIAL'}")

    print("\nMaterial em volta dos insertos (parede mínima de 1,5 mm):")
    lista = []   # (peça, eixo, centro, face, sentido, nome)
    for (y, z) in TAMPA_PARAF:
        alvo = "casca-frente" if y < SPLIT_Y else "casca-tras"
        lista += [(alvo, "x", (y, z), TAMPA_ESP, +1, "tampa esq."), (alvo, "x", (y, z), W - TAMPA_ESP, -1, "tampa dir.")]
    xi = PAREDE + ABA - TAMPA_ESP + 0.3
    for zg in GRADE_PARAF_Z:
        lista += [("grade-frontal", "x", (GRADE_PARAF_Y, zg), xi, +1, "grade esq."),
                  ("grade-frontal", "x", (GRADE_PARAF_Y, zg), W - xi, -1, "grade dir.")]
    for yb in BAND_TAB_Y:
        lista.append(("bandeja", "z", (BAND_X0 - 6.35, yb), PAREDE + 0.2, +1, "fundo da bandeja"))
    for zb in BAND_TRAS_Z:
        lista.append(("bandeja", "y", (BAND_X0 - 4.0, zb), D - PAREDE, -1, "traseira da bandeja"))
    for fx, fz in fan_furos():
        lista.append(("grade-frontal", "y", (fx, fz), PAREDE + GRADE_ESP + FAN_BOSS, -1, "ventoinha"))
    piores = {}
    for alvo, eixo, centro, face, sentido, nome in lista:
        a0, a1 = sorted((face, face + sentido * (INS_P - 0.3)))
        anel = cil(eixo, centro, INS_D / 2 + 1.5, a0, a1) - cil(eixo, centro, INS_D / 2, a0 - 1, a1 + 1)
        frac = (anel ^ pecas[alvo]).volume() / anel.volume()
        piores[nome] = min(piores.get(nome, 1.0), frac)
    for nome, frac in piores.items():
        ok &= frac > 0.97
        print(f"  {nome:20s} {100 * frac:5.1f}% {'ok' if frac > 0.97 else 'FALTA MATERIAL'}")

    if a.montado:
        salvar_stl(uniao(list(pecas.values())), a.saida / "montagem.stl")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
