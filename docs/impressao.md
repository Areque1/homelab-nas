# Impressão do gabinete (Creality Ender-3 V3 KE)

As peças estão em [`../cad/stl/`](../cad/stl/), já giradas na posição de
impressão: é só abrir no fatiador (Creality Print ou OrcaSlicer). **Nenhuma peça
precisa de suporte nem de brim.** As duas cascas ocupam 216 dos 220 mm da mesa:
desligue o brim e a saia (skirt), centralize a peça e confira os limites no fatiador.

## Configuração

Parta do perfil de PETG da Ender-3 V3 KE no Creality Print e ajuste:

| Parâmetro | Valor | Motivo |
|---|---|---|
| Material | PETG 1,75 mm | o PLA amolece perto de 60 °C e empena com o calor dos HDs ligados 24 horas |
| Bico / mesa | 235-245 °C / 70-80 °C | faixa normal do PETG |
| Camada | 0,2 mm | bom acabamento nos frisos sem demorar demais |
| Paredes | 3 (4 na bandeja) | as paredes do gabinete têm 3 mm e saem quase maciças; a bandeja segura os HDs |
| Preenchimento | 20-25%, giroide | |
| Parede externa | 60-80 mm/s | o PETG rápido demais deixa fios e brilho irregular nos frisos |
| Ventoinha da peça | 30-50% | mais que isso enfraquece a união entre camadas |
| Mesa | PEI texturizada, limpa com álcool | a face que encosta na mesa é a face visível da casca e da grade |

## Peças e ordem sugerida

| Ordem | Peça | Observação |
|---|---|---|
| 1 | `pci-suporte.stl` | menor peça (~5 g): serve para testar o PETG e o furo do inserto; guarde para a placa de rede |
| 2 | `grade-frontal.stl` | serve para testar o furo do botão e a ventoinha |
| 3 | `bandeja.stl` | antes de imprimir, confira os furos da placa (ver [`montagem.md`](montagem.md)) |
| 4 | `casca-frente.stl` | a face da frente fica na mesa |
| 5 | `casca-tras.stl` | confira a posição do I/O antes (ver [`montagem.md`](montagem.md)) |
| 6 | `tampa-esquerda.stl` | lado dos HDs, fechada |
| 7 | `tampa-direita.stl` | lado do cooler, com rasgos de ventilação |
| 8 | `pci-espelho-cego.stl` | fecha a abertura do PCIe por enquanto |

## Filamento

Estimativa a partir do volume das peças. As paredes de 3 mm saem quase maciças,
então o preenchimento muda pouco o total. O Creality Print mostra o valor exato
ao fatiar.

| Peça | PETG |
|---|---:|
| `casca-frente.stl` | ~195 g |
| `casca-tras.stl` | ~250 g |
| `tampa-esquerda.stl` | ~130 g |
| `tampa-direita.stl` | ~105 g |
| `grade-frontal.stl` | ~75 g |
| `bandeja.stl` | ~240 g |
| `pci-espelho-cego.stl` e `pci-suporte.stl` | ~10 g |
| **Total** | **~1.005 g** |

Todas as peças saem em **PETG branco**. Com 2 rolos de 1 kg sobra filamento
para reimprimir qualquer peça que falhar. Imprima as peças visíveis (cascas,
tampas e grade) do mesmo rolo, ou de rolos do mesmo lote: brancos de lotes
diferentes podem ter tons um pouco diferentes.

## Capa da fonte

Também em PETG branco, sem suporte. Gera pelo `cad/capa_fonte.py`.

| Peça | Tamanho na mesa (mm) | PETG | Observação |
|---|---|---:|---|
| `fonte-capa.stl` | 219 × 136 × 57 | ~160 g | topo na mesa; usa quase a mesa inteira (219 de 220 mm) |
| `fonte-bornes.stl` | 57 × 136 × 35 | ~50 g | parede dos prensa-cabos na mesa |
| `fonte-pe-bornes.stl` | 54 × 136 × 7 | ~25 g | |
| `fonte-pe.stl` | 23 × 136 × 3 | ~10 g | |

Total do projeto com a capa: **~1,3 kg**. Os 2 rolos de 1 kg continuam dando,
com ~750 g de sobra.

Antes de imprimir a capa, **meça a fonte** (comprimento sem os bornes, largura e
altura) e ajuste `FONTE_C`, `FONTE_L` e `FONTE_A` no início do
[`../cad/capa_fonte.py`](../cad/capa_fonte.py). Uma fonte com mais de 216 mm de
comprimento não cabe na mesa da Ender-3 V3 KE; o script avisa.

## Insertos roscados

São 31 insertos M3 (4,5 mm de diâmetro × 6 mm), nos furos de 4,0 mm:

| Onde | Quantos |
|---|---|
| Cantos das duas cascas (parafusos das tampas) | 8 |
| Orelhas laterais da grade (fixação na casca) | 4 |
| Torres da grade (ventoinha) | 4 |
| Bandeja: 4 abas no fundo e 2 nervuras atrás | 6 |
| Traseira: espelho cego ou suporte do PCIe (por fora) | 2 |
| Suporte do PCIe: aba da placa de rede | 1 |
| Capa da fonte: colunas da luva (4) e da tampa dos bornes (2) | 6 |

Como colocar:

1. Ferro de solda a 220-240 °C, com uma ponta reservada só para isso.
2. Apoie o inserto reto no furo e deixe descer quase pelo próprio peso.
3. Pare quando ficar 0,2 mm abaixo da superfície; nivele com algo plano e espere
   esfriar antes de apertar parafusos.

Se os insertos do seu kit tiverem outra medida, ajuste `INS_D` e `INS_P` no
[`../cad/gabinete.py`](../cad/gabinete.py) e gere os STL de novo.
