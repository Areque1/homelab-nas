#!/usr/bin/env python3
"""Refaz as imagens do gabinete em cad/previas/ a partir do gabinete.py.

Uso:
    pip install -r cad/requirements.txt -r cad/requirements-previas.txt
    python cad/previas.py                  # todas as imagens
    python cad/previas.py montado interno  # só algumas

A imagem da capa da fonte (capa-fonte.png) não é gerada aqui.
"""
from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

import numpy as np
import pyvista as pv
from PIL import Image

import gabinete as g

PLASTICO, FUNDO = "#dcd9d0", "#f5f3ee"
CORES = {"HD": "#3a3a3e", "SSD": "#a02424", "placa-mãe": "#17502a", "cooler": "#55585e",
         "placa de rede": "#1f4f8f", "espelho": "#b9bcc2", "aba": "#b9bcc2",
         "ventoinha": "#1a1a1a", "portas": "#9a9da3"}
FECHADO = ["casca-frente", "casca-tras", "tampa-esquerda", "tampa-direita", "grade-frontal", "bandeja"]
ABERTO = ["casca-frente", "casca-tras", "grade-frontal", "bandeja", "pci-suporte"]


def malha(m: g.M) -> pv.PolyData:
    k = m.to_mesh()
    v = np.asarray(k.vert_properties)[:, :3]
    t = np.asarray(k.tri_verts)
    return pv.PolyData(v, np.hstack([np.full((len(t), 1), 3), t]).ravel())


class Cena:
    def __init__(self, pecas, comps, quadros, tamanho):
        self.pecas, self.comps = pecas, comps
        self.pl = pv.Plotter(off_screen=True, shape=quadros, window_size=tamanho, border=False)

    def peca(self, nome, d=(0, 0, 0)):
        self.solido(self.pecas[nome].translate(d))

    def solido(self, m):
        self.pl.add_mesh(malha(m), color=PLASTICO, ambient=0.15)

    def componentes(self, grupos, d=(0, 0, 0)):
        for nome, m in self.comps.items():
            for grupo in grupos:
                if nome.startswith(grupo):
                    self.pl.add_mesh(malha(m.translate(d)), color=CORES[grupo])

    def camera(self, direcao, zoom=1.0, paralela=False):
        c = np.array(self.pl.center)
        if paralela:
            self.pl.enable_parallel_projection()
        self.pl.camera_position = [tuple(c + np.array(direcao) * 600), tuple(c), (0, 0, 1)]
        self.pl.reset_camera()
        self.pl.camera.zoom(zoom)

    def salvar(self, destino: Path):
        self.pl.set_background(FUNDO)
        self.pl.enable_anti_aliasing("ssaa")
        with tempfile.TemporaryDirectory() as tmp:
            bruto = Path(tmp) / "bruto.png"
            self.pl.screenshot(str(bruto))
            self.pl.close()
            Image.open(bruto).convert("RGB").quantize(128, dither=0).save(destino, optimize=True)


def montado(p, c):
    s = Cena(p, c, (1, 2), (1800, 800))
    for i, d in enumerate([(1, -1.3, 0.6), (1, 1.3, 0.6)]):
        s.pl.subplot(0, i)
        for n in FECHADO + ["pci-espelho-cego"]:
            s.peca(n)
        s.camera(d)
    return s


def interno(p, c):
    s = Cena(p, c, (1, 2), (1800, 800))
    for i, d in enumerate([(1.4, 0.9, 0.45), (-1.4, -0.7, 0.45)]):
        s.pl.subplot(0, i)
        for n in ABERTO:
            s.peca(n)
        s.componentes(CORES)
        s.camera(d)
    return s


def explodido(p, c):
    s = Cena(p, c, (1, 1), (1300, 950))
    for n, d in {"casca-frente": (0, -170, 0), "grade-frontal": (0, -110, 0), "casca-tras": (0, 190, 0),
                 "pci-suporte": (0, 235, 0), "tampa-esquerda": (-150, 0, 0),
                 "tampa-direita": (190, 0, 0), "bandeja": (0, 0, 0)}.items():
        s.peca(n, d)
    s.componentes(["HD", "SSD"])
    s.componentes(["placa-mãe", "cooler", "placa de rede", "espelho", "aba", "portas"], (25, 0, 0))
    s.componentes(["ventoinha"], (0, -60, 0))
    s.camera((1, -1.1, 0.6), 1.55)
    return s


def pecas(p, c):
    s = Cena(p, c, (2, 4), (1800, 900))
    for i, n in enumerate(p):
        s.pl.subplot(i // 4, i % 4)
        s.solido(g.para_impressao(n, p[n]))
        s.pl.add_text(n, font_size=10, color="#444444")
        s.camera((1, -1, 0.9))
    return s


def vistas(p, c):
    s = Cena(p, c, (1, 3), (1800, 750))
    for i, d in enumerate([(0, -1, 0), (0, 1, 0), (1, 0, 0)]):
        s.pl.subplot(0, i)
        for n in FECHADO + (["pci-suporte"] if i == 1 else []):
            s.peca(n)
        if i == 1:
            s.componentes(["portas", "espelho", "aba"])
        s.camera(d, 1.3, True)
    return s


IMAGENS = {f.__name__: f for f in (montado, interno, explodido, pecas, vistas)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("imagens", nargs="*", help=f"{', '.join(IMAGENS)} (padrão: todas)")
    ap.add_argument("--saida", type=Path, default=Path(__file__).with_name("previas"))
    a = ap.parse_args()
    if ruins := set(a.imagens) - set(IMAGENS):
        ap.error(f"imagem desconhecida: {', '.join(sorted(ruins))}")
    a.saida.mkdir(parents=True, exist_ok=True)
    frente, tras = g.cascas()
    p = {"casca-frente": frente, "casca-tras": tras, "tampa-esquerda": g.tampa("esq"),
         "tampa-direita": g.tampa("dir"), "grade-frontal": g.grade(), "bandeja": g.bandeja(),
         "pci-suporte": g.suporte_pci(), "pci-espelho-cego": g.espelho_cego()}
    c = g.componentes()
    for nome in a.imagens or IMAGENS:
        IMAGENS[nome](p, c).salvar(a.saida / f"{nome}.png")
        print(f"{nome}.png")


if __name__ == "__main__":
    main()
