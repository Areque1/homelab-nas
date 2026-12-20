#!/usr/bin/env python3
"""Capa da fonte chaveada de 12 V (tipo colmeia, bornes numa das pontas).

Fecha os bornes de 127/220 V, prende os cabos com prensa-cabos e deixa o ar
passar por baixo e sair por cima. Segue o visual do gabinete: cantos
arredondados e frisos nas laterais.

Uso:
    python cad/capa_fonte.py            # gera cad/stl/fonte-*.stl e confere tudo
    python cad/capa_fonte.py --montado  # também salva cad/stl/fonte-montagem.stl

Peças:
    fonte-capa     luva que cobre o topo e as laterais da fonte (impressa de cabeça para baixo)
    fonte-bornes   tampa da ponta dos bornes, com os furos dos prensa-cabos (em pé)
    fonte-pe-bornes  pé sob a tampa dos bornes, fecha o fundo dessa ponta
    fonte-pe       pé da outra ponta

Eixos (mm): X = comprimento da fonte (bornes em X = 0), Y = largura (centro em 0),
Z = altura (Z = 0 é a face de cima dos pés, onde a fonte apoia).

**Meça a sua fonte antes de imprimir** e ajuste FONTE_C, FONTE_L e FONTE_A.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import manifold3d as mf

from gabinete import (CS, INS_D, INS_P, MESA, M, caixa, cil, escareado, ext_yz, inserto,
                      ret_arred, salvar_stl, uniao)

# ---------------------------------------------------------------- parâmetros
# Fonte (meça a sua: comprimento sem contar os bornes, largura, altura)
FONTE_C, FONTE_L, FONTE_A = 215.0, 115.0, 50.0
FOLGA = 0.5                 # folga em volta da fonte

PAREDE = 2.5
COLUNA = 7.5                # colunas ao lado da fonte: recebem os insertos e centralizam a fonte
VAO_TOPO = 4.0              # espaço de ar entre a fonte e o topo da capa
BORNES = 28.0               # espaço para os fios na frente dos bornes
LABIO = 8.0                 # aba na ponta oposta aos bornes, que segura a fonte
R_TOPO = 5.0                # arredondamento das arestas do topo
LINGUETA, LING_C = 1.6, 4.0 # lingueta da tampa dos bornes que entra na capa
PE_ESP = 3.0                # espessura dos pés

# Prensa-cabos (furo no painel): PG9 para o cabo de força, PG11 para o cabo PP 2 x 1,5 mm²
PG9_D, PG11_D = 15.5, 18.8
PG9_PORCA, PG11_PORCA = 21.0, 24.5   # porca por dentro (diâmetro entre cantos, com folga)

FRISO_PASSO, FRISO_LARG, FRISO_PROF = 3.0, 1.2, 0.6
RASGO_LARG, RASGO_PASSO = 2.5, 6.0

# ---------------------------------------------------------------- derivados
YF = FONTE_L / 2 + FOLGA             # meia largura do vão da fonte
YI = YF + COLUNA                      # meia largura interna
YE = YI + PAREDE                      # meia largura externa
ZI = FONTE_A + VAO_TOPO               # altura interna
ZE = ZI + PAREDE                      # altura externa
X_JUNTA = -FOLGA                      # face de encontro entre a capa e a tampa dos bornes
X_FIM = FONTE_C + FOLGA               # face interna da aba do fundo
X_CAPA1 = X_FIM + PAREDE
X_TAMPA0 = X_JUNTA - 0.1 - BORNES - PAREDE   # face externa da tampa dos bornes
Y_COL = YF + COLUNA / 2               # centro das colunas

COL_CAPA_X = [(X_JUNTA + LING_C + 1.5, X_JUNTA + LING_C + 13.5), (X_FIM - 12.0, X_FIM)]
COL_TAMPA_X = (X_TAMPA0 + PAREDE - 0.5, X_TAMPA0 + PAREDE + 11.0)
PG = [(-30.0, PG9_D, PG9_PORCA, "cabo de força (PG9)"), (30.0, PG11_D, PG11_PORCA, "saída 12 V (PG11)")]
PG_Z = ZI / 2


def perfil(y0, y1, z1, r, z0=0.0) -> CS:
    """Seção (Y, Z) com só as arestas de cima arredondadas; base reta em z0."""
    return ret_arred(y0, y1, z0 - r - 1, z1, r) ^ CS.square((y1 - y0, z1 - z0)).translate((y0, z0))


def ext_x(cs: CS, x0: float, x1: float) -> M:
    return ext_yz(cs, x0, x1)


def centro_col(xs):
    return (xs[0] + xs[1]) / 2


# ---------------------------------------------------------------- peças
def capa() -> M:
    ext = ext_x(perfil(-YE, YE, ZE, R_TOPO), X_JUNTA, X_CAPA1)
    vao = ext_x(perfil(-YI, YI, ZI, R_TOPO - PAREDE, -1), X_JUNTA - 1, X_FIM)
    c = ext - vao

    # aba da ponta oposta aos bornes: moldura em U com abertura para o ar sair
    abertura = CS.square((2 * (YF - LABIO), FONTE_A - LABIO + 1)).translate((-(YF - LABIO), -1))
    c = c - ext_x(abertura, X_FIM - 1, X_CAPA1 + 1)

    # colunas (centralizam a fonte e recebem os insertos dos pés)
    cols = []
    for xa, xb in COL_CAPA_X:
        for s in (-1, 1):
            cols.append(caixa(xa, xb, min(s * YF, s * (YI + 0.5)), max(s * YF, s * (YI + 0.5)), 0, ZI + 0.5))
    # nervuras sob o topo que seguram a fonte para baixo
    for xn in (FONTE_C * 0.3, FONTE_C * 0.7):
        cols.append(caixa(xn - 1.5, xn + 1.5, -40, 40, FONTE_A + FOLGA, ZI + 0.5))
    c = c + uniao(cols)
    c = c - uniao([inserto("z", (centro_col(xs), s * Y_COL), 0.0, +1)
                   for xs in COL_CAPA_X for s in (-1, 1)])

    # rasgos de ventilação no topo (entre as nervuras)
    rasgos = []
    x = 20.0
    while x <= FONTE_C - 20.0:
        if all(abs(x - xn) > 5 for xn in (FONTE_C * 0.3, FONTE_C * 0.7)):
            rasgos.append(caixa(x - RASGO_LARG / 2, x + RASGO_LARG / 2, -45, 45, ZI - 1, ZE + 1))
        x += RASGO_PASSO
    c = c - uniao(rasgos)

    return c - frisos(X_JUNTA + 4, X_CAPA1 - 4)


def frisos(x0: float, x1: float) -> M:
    """Frisos horizontais nas duas laterais (visual do gabinete)."""
    f = []
    z = 6.0
    while z <= ZE - R_TOPO - 2:
        f.append(caixa(x0, x1, YE - FRISO_PROF, YE + 1, z - FRISO_LARG / 2, z + FRISO_LARG / 2))
        f.append(caixa(x0, x1, -YE - 1, -YE + FRISO_PROF, z - FRISO_LARG / 2, z + FRISO_LARG / 2))
        z += FRISO_PASSO
    return uniao(f)


def tampa_bornes() -> M:
    x1 = X_JUNTA - 0.1
    ext = ext_x(perfil(-YE, YE, ZE, R_TOPO), X_TAMPA0, x1)
    vao = ext_x(perfil(-YI, YI, ZI, R_TOPO - PAREDE, -1), X_TAMPA0 + PAREDE, x1 + 1)
    t = ext - vao
    # lingueta que entra na capa (U: topo e laterais)
    lg = (ext_x(perfil(-YI + 0.2, YI - 0.2, ZI - 0.2, R_TOPO - PAREDE - 0.2), x1 - 0.5, X_JUNTA + LING_C)
          - ext_x(perfil(-YI + 0.2 + LINGUETA, YI - 0.2 - LINGUETA, ZI - 0.2 - LINGUETA,
                         R_TOPO - PAREDE - 0.2 - LINGUETA, -1), x1 - 1, X_JUNTA + LING_C + 1))
    t = t + lg
    # colunas com inserto junto à parede dos prensa-cabos
    cols = [caixa(*COL_TAMPA_X, min(s * YF, s * (YI + 0.5)), max(s * YF, s * (YI + 0.5)), 0, ZI + 0.5)
            for s in (-1, 1)]
    t = t + uniao(cols)
    t = t - uniao([inserto("z", (centro_col(COL_TAMPA_X), s * Y_COL), 0.0, +1) for s in (-1, 1)])
    # furos dos prensa-cabos
    for y, d, _, _ in PG:
        t = t - cil("x", (y, PG_Z), d / 2, X_TAMPA0 - 1, X_TAMPA0 + PAREDE + 1)
    return t - frisos(X_TAMPA0 + 4, x1 - 2)


def pe(x0: float, x1: float, parafusos: list[tuple[float, float]], batente: bool) -> M:
    p = caixa(x0, x1, -YE, YE, -PE_ESP, 0.0)
    if batente:   # batente que impede a fonte de escorregar para o lado dos bornes
        p = p + caixa(X_JUNTA - 2.6, X_JUNTA - 0.6, -40, 40, -0.5, 4.0)
    for (x, y) in parafusos:
        p = p - escareado("z", (x, y), -PE_ESP, +1, PE_ESP + 1)
    for x in (x0 + 12, x1 - 12):
        for y in (-YE + 12, YE - 12):
            p = p - cil("z", (x, y), 5.5, -PE_ESP - 1, -PE_ESP + 0.8)   # pé de borracha
    return p


def pe_bornes() -> M:
    xs = [centro_col(COL_TAMPA_X), centro_col(COL_CAPA_X[0])]
    return pe(X_TAMPA0, COL_CAPA_X[0][1] + 6, [(x, s * Y_COL) for x in xs for s in (-1, 1)], True)


def pe_fundo() -> M:
    x = centro_col(COL_CAPA_X[1])
    return pe(COL_CAPA_X[1][0] - 8, X_CAPA1, [(x, s * Y_COL) for s in (-1, 1)], False)


def pecas() -> dict[str, M]:
    return {"fonte-capa": capa(), "fonte-bornes": tampa_bornes(),
            "fonte-pe-bornes": pe_bornes(), "fonte-pe": pe_fundo()}


def componentes() -> dict[str, M]:
    c = {"fonte": caixa(0, FONTE_C, -FONTE_L / 2, FONTE_L / 2, 0, FONTE_A)}
    for y, _, porca, nome in PG:
        c[f"porca do {nome}"] = cil("x", (y, PG_Z), porca / 2, X_TAMPA0 + PAREDE, X_TAMPA0 + PAREDE + 8)
    return c


def para_impressao(nome: str, m: M) -> M:
    giro = {"fonte-capa": (180, 0, 0),       # topo na mesa
            "fonte-bornes": (0, -90, 0),     # parede dos prensa-cabos na mesa
            "fonte-pe-bornes": (0, 0, 0), "fonte-pe": (0, 0, 0)}[nome]
    m = m.rotate(giro)
    x0, y0, z0, x1, y1, z1 = m.bounding_box()
    return m.translate((-(x0 + x1) / 2, -(y0 + y1) / 2, -z0))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--saida", type=Path, default=Path(__file__).with_name("stl"))
    ap.add_argument("--montado", action="store_true", help="salva também a montagem para conferência")
    a = ap.parse_args()
    a.saida.mkdir(parents=True, exist_ok=True)
    P = pecas()
    ok = True

    print(f"Fonte: {FONTE_C:.0f} x {FONTE_L:.0f} x {FONTE_A:.0f} mm")
    print(f"Capa montada: {X_CAPA1 - X_TAMPA0:.1f} x {2 * YE:.1f} x {ZE + PE_ESP:.1f} mm (C x L x A, com os pés)")
    print("\nPeças (orientação de impressão) — mesa da Ender-3 V3 KE: 220 x 220 x 240 mm")
    for nome, m in P.items():
        p = para_impressao(nome, m)
        x0, y0, z0, x1, y1, z1 = p.bounding_box()
        tam = (x1 - x0, y1 - y0, z1 - z0)
        cabe = all(t <= l for t, l in zip(tam, MESA))
        ok &= cabe
        print(f"  {nome:16s} {tam[0]:6.1f} x {tam[1]:6.1f} x {tam[2]:6.1f}  "
              f"{m.volume() / 1000:5.1f} cm³ (~{m.volume() / 1000 * 1.27 * 0.9:.0f} g)  "
              f"{'cabe' if cabe else 'NÃO CABE'}")
        salvar_stl(p, a.saida / f"{nome}.stl")

    print("\nColisões (volume em mm³):")
    erros = []
    for cn, cm in componentes().items():
        for pn, pm in P.items():
            v = (cm ^ pm).volume()
            if v > 1.0:
                erros.append(f"  COLISÃO  {cn} x {pn}: {v:.1f}")
    nomes = list(P)
    for i in range(len(nomes)):
        for j in range(i + 1, len(nomes)):
            v = (P[nomes[i]] ^ P[nomes[j]]).volume()
            if v > 1.0:
                erros.append(f"  COLISÃO  {nomes[i]} x {nomes[j]}: {v:.1f}")
    ok &= not erros
    print("\n".join(erros) if erros else "  nenhuma")

    print("\nMaterial em volta dos insertos (parede mínima de 1,5 mm):")
    lista = [("fonte-capa", (centro_col(xs), s * Y_COL)) for xs in COL_CAPA_X for s in (-1, 1)]
    lista += [("fonte-bornes", (centro_col(COL_TAMPA_X), s * Y_COL)) for s in (-1, 1)]
    for alvo, (x, y) in lista:
        anel = cil("z", (x, y), INS_D / 2 + 1.5, 0.0, INS_P - 0.3) - cil("z", (x, y), INS_D / 2, -1, INS_P + 1)
        frac = (anel ^ P[alvo]).volume() / anel.volume()
        ok &= frac > 0.97
        print(f"  {alvo:14s} X {x:6.1f} Y {y:6.1f}: {100 * frac:5.1f}% {'ok' if frac > 0.97 else 'FALTA MATERIAL'}")

    if a.montado:
        salvar_stl(uniao(list(P.values())), a.saida / "fonte-montagem.stl")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
