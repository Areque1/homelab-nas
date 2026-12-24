# Gabinete do NAS (desenho próprio)

Gabinete em pé para a placa **TGT H61-T** (170 × 190 mm), **2 HDs de 3,5"**, **1 SSD de 2,5"**,
ventoinha de 92 mm, cooler de até 68 mm, uma placa PCIe **low profile** e
PicoPSU com fonte externa de 12 V. Medidas externas: **168 × 214 × 216 mm**
(7,8 L). Todas as peças cabem na mesa da **Creality Ender-3 V3 KE**
(220 × 220 × 240 mm).

![Gabinete montado](previas/montado.png)

O visual segue a ideia do gabinete do
[vídeo de referência](https://www.youtube.com/watch?v=0SWVslcWwMs): moldura
arredondada com frisos, grade frontal em espinha de peixe e tampas laterais com
parafusos nos cantos. Aqui todas as peças saem em PETG branco. O desenho e as medidas são próprios. Nenhum
arquivo do modelo do vídeo foi usado ou copiado: a licença dele não permite
modificar nem redistribuir.

## Arquivos

| Arquivo | O que é |
|---|---|
| [`gabinete.py`](gabinete.py) | modelo paramétrico: gera os STL e confere encaixes e colisões |
| [`capa_fonte.py`](capa_fonte.py) | capa da fonte chaveada de 12 V, no mesmo esquema |
| [`previas.py`](previas.py) | refaz as imagens do gabinete em `previas/` |
| [`stl/`](stl/) | peças prontas, já na posição de impressão |
| [`previas/`](previas/) | imagens geradas a partir do modelo |

| Peça | Tamanho na mesa (mm) | PETG |
|---|---|---:|
| `casca-frente.stl` | 168 × 216 × 112 | ~195 g |
| `casca-tras.stl` | 168 × 216 × 107 | ~250 g |
| `tampa-esquerda.stl` (lado dos HDs, fechada) | 196 × 198 × 3 | ~130 g |
| `tampa-direita.stl` (lado do cooler, ventilada) | 196 × 198 × 3 | ~105 g |
| `grade-frontal.stl` | 156 × 204 × 12 | ~75 g |
| `bandeja.stl` (placa-mãe, HDs e SSD) | 210 × 175 × 65 | ~240 g |
| `pci-espelho-cego.stl` (fecha a abertura enquanto não há placa de rede) | 72 × 46 × 2 | ~5 g |
| `pci-suporte.stl` (prende a placa de rede) | 14 × 47 × 10 | ~5 g |

![Peças na posição de impressão](previas/pecas.png)

## Como fica por dentro

![Vista explodida](previas/explodido.png)

- **Lado esquerdo:** os 2 HDs ficam deitados de lado, um ao lado do outro, presos
  em trilhos com rasgos longos. Qualquer posição de furo lateral serve. Entre os
  HDs há um vão de 7 mm para o ar passar.
- **No meio:** a bandeja vertical. Os HDs e o SSD ficam de um lado, e a placa-mãe
  do outro, sobre espaçadores de latão de 6 mm.
- **Lado direito:** a placa-mãe com os componentes virados para a tampa
  ventilada, o processador embaixo e o slot PCIe em cima. Sobram **84,7 mm** acima
  da placa (81,7 mm junto às bordas da tampa). O cooler de 68 mm fica a 16,7 mm
  da tampa, por isso ela não precisa de ressalto.
- **Frente:** a grade com a ventoinha de 92 mm puxando ar para os HDs e a placa,
  e o botão de 12 mm.
- **Traseira:** a abertura padrão do espelho de I/O (158,75 × 44,45 mm), com a
  parede afinada a 1,2 mm para o espelho metálico encaixar. Também ficam ali o
  jack DC, a saída de ar dos HDs e 2 parafusos da bandeja.
- **PCIe:** acima do I/O fica a janela para o conector da placa de rede. A aba do
  espelho low profile atravessa a parede e é parafusada no `pci-suporte`, por
  fora. Os rasgos do suporte permitem ajustar a altura em ±1,5 mm.
- **SSD:** fica preso na bandeja, abaixo dos HDs.

![Por dentro, sem as tampas](previas/interno.png)

## O que o script confere

O `gabinete.py` só termina sem erro se todas as conferências passarem:

- cada peça cabe na mesa da Ender-3 V3 KE;
- nenhuma peça impressa colide com outra;
- nenhuma peça colide com os componentes: HDs e seus conectores, SSD, placa,
  cooler VC-120, memória e PicoPSU (52 mm acima da placa), portas de I/O, placa de
  rede com o espelho e o plugue RJ45, ventoinha, botão, jack DC e espaçadores;
- há material em volta dos 4 furos da placa-mãe e de todos os insertos
  (parede de pelo menos 1,5 mm).

## Gerar de novo

```bash
python3 -m venv .venv
.venv/bin/pip install -r cad/requirements.txt
.venv/bin/python cad/gabinete.py           # refaz cad/stl/ e mostra as conferências
.venv/bin/python cad/gabinete.py --montado # também salva stl/montagem.stl, só para ver montado
```

Se mudar o modelo, refaça também as imagens:

```bash
.venv/bin/pip install -r cad/requirements-previas.txt
.venv/bin/python cad/previas.py
```

Parâmetros que você pode precisar ajustar, no topo do `gabinete.py`:

| Parâmetro | Padrão | Quando mudar |
|---|---|---|
| `IO_OFFSET_Z` | 0 | se as portas da placa não coincidirem com a abertura do I/O |
| `SLOT_U` | 182,58 mm | se o centro do slot PCIe estiver a outra distância da borda da placa do lado da CPU |
| `INS_D`, `INS_P` | 4,0 / 6,8 mm | se os insertos do seu kit não forem M3 × 6 mm com 4,5 mm de diâmetro |
| `COOLER_L`, `COOLER_ALT` | 124 / 68 mm | se trocar o cooler |
| `COMP_ALT` | 52 mm | altura da PicoPSU e da memória acima da placa |
| `BOTAO_D` | 12,2 mm | se o botão não for de 12 mm |
| `DC_D` | 11,5 mm | furo do jack DC de painel que você comprar |

## Medidas usadas

- **Placa-mãe TGT H61-T:** 170 × 190 mm
  ([manual](https://drivers.pichau.com.br/tgt/manual/TGT-H61-T.pdf)). A **borda das
  portas é a de 190 mm** e a profundidade é de 170 mm. O manual não diz qual é
  qual: isso saiu da foto oficial de cima, usando como escala os furos do cooler
  LGA 1155, que formam um quadrado de 75 mm.
- **Furos da placa:** padrão C, F, H e J do ATX, com 157,48 mm ao longo das portas
  e 154,94 mm na profundidade; o furo F é recuado 22,86 mm. Ficam a 6,35 mm da borda
  do lado da CPU e a 10,16 mm da borda das portas. Fonte: *Mini-ITX Addendum 2.0*
  da Intel, figura 3. Na foto, as posições batem com ~1,5 mm de diferença.
- **Abertura do I/O:** 158,75 × 44,45 mm, começando 2,44 mm além da borda da placa do
  lado da CPU e 3,81 mm abaixo da face de cima da placa (*microATX 1.2*, figura 4).
- **Slot e placa PCIe low profile:** *PCI Express CEM 2.0*, figuras 6-8, 6-9, 6-13 e
  6-17. Pela norma, o centro do slot fica a 182,6 mm da borda do lado da CPU; na
  foto, a ~183,6 mm. A janela tem folga para essa diferença, mas confira na placa.
- **Cooler Hawin VC-120:** 124 × 124 × 68 mm, medida informada pelas lojas.
- **HD de 3,5":** 147 × 101,6 × 26,1 mm, com furos laterais a 6,35 mm da face de
  baixo (SFF-8301).
- **SSD de 2,5":** 100 × 69,85 × 7 mm, com furos inferiores a 76,6 × 61,72 mm
  (SFF-8201). Os furos da bandeja são rasgos de ±4 mm.

**Nenhuma dessas medidas da placa foi conferida na peça real ainda.** Antes de imprimir a
casca de trás, confira com a placa na mão (ver
[`../docs/montagem.md`](../docs/montagem.md)).

## Capa da fonte chaveada

O [`capa_fonte.py`](capa_fonte.py) gera a capa da fonte de 12 V, no mesmo visual
do gabinete. É uma luva que cobre o topo e as laterais da fonte, mais uma tampa
na ponta dos bornes com furos para prensa-cabos PG9 (força) e PG11 (12 V), e
dois pés. O ar entra por baixo, entre os pés, e sai pelos rasgos do topo e pela
abertura da outra ponta.

![Capa da fonte](previas/capa-fonte.png)

| Peça | Tamanho na mesa (mm) | PETG |
|---|---|---:|
| `fonte-capa.stl` | 219 × 136 × 57 | ~160 g |
| `fonte-bornes.stl` | 57 × 136 × 35 | ~50 g |
| `fonte-pe-bornes.stl` | 54 × 136 × 7 | ~25 g |
| `fonte-pe.stl` | 23 × 136 × 3 | ~10 g |

Montada, a capa mede 249 × 136 × 60 mm. Ela foi feita para uma fonte de
**215 × 115 × 50 mm** com os bornes numa das pontas. Meça a sua e ajuste
`FONTE_C`, `FONTE_L` e `FONTE_A` antes de gerar:

```bash
.venv/bin/python cad/capa_fonte.py
```

O script confere se as peças cabem na mesa, se a fonte e as porcas dos
prensa-cabos não colidem com a capa e se há parede em volta dos 6 insertos.

## Licença

Este projeto (modelos, código e documentação) está sob a
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](../LICENSE).
Qualquer pessoa pode imprimir, modificar e redistribuir, inclusive para vender,
desde que dê o crédito, indique o que mudou e mantenha o link da licença.

## Alternativa com licença aberta

Se quiser um gabinete já testado por outras pessoas, o
[Mini ITX NAS](https://www.printables.com/model/1132164-mini-itx-nas), de
HoustonsProblem (CC BY 4.0), comporta 4 HDs e 1 SSD com ventoinha de 120 mm. A
maior peça dele mede 178 × 178 × 185 mm e também cabe na Ender-3 V3 KE.
