# Impressão do gabinete (Creality Ender-3 V3 KE)

As peças estão em [`../cad/stl/`](../cad/stl/), já giradas na posição de
impressão: é só abrir no fatiador (Creality Print ou OrcaSlicer). **Nenhuma peça
precisa de suporte nem de brim.**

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

## Peças, cor e ordem sugerida

| Ordem | Peça | Cor | Observação |
|---|---|---|---|
| 1 | `grade-frontal.stl` | escura | menor peça: serve para testar o furo do botão, os insertos e a ventoinha |
| 2 | `bandeja.stl` | escura (fica escondida) | antes de imprimir, confira os furos da placa (ver [`montagem.md`](montagem.md)) |
| 3 | `casca-frente.stl` | clara | a face da frente fica na mesa |
| 4 | `casca-tras.stl` | clara | confira a posição do I/O antes (ver [`montagem.md`](montagem.md)) |
| 5 | `tampa-esquerda.stl` | clara | lado dos HDs, fechada |
| 6 | `tampa-direita.stl` | clara | lado do cooler, com rasgos de ventilação |

## Filamento

Estimativa a partir do volume das peças. As paredes de 3 mm saem quase maciças,
então o preenchimento muda pouco o total. O Creality Print mostra o valor exato
ao fatiar.

| Peça | Cor | PETG |
|---|---|---:|
| `casca-frente.stl` | clara | ~165 g |
| `casca-tras.stl` | clara | ~195 g |
| `tampa-esquerda.stl` | clara | ~115 g |
| `tampa-direita.stl` | clara | ~95 g |
| `grade-frontal.stl` | escura | ~55 g |
| `bandeja.stl` | escura | ~220 g |
| **Total** | | **~845 g** (~570 g claro + ~275 g escuro) |

Com a bandeja na cor escura, um rolo de 1 kg de cada cor sobra para reimprimir
qualquer peça que falhar. Imprimindo tudo numa cor só, o rolo de 1 kg fica no
limite (~150 g de sobra).

## Insertos roscados

São 22 insertos M3 (4,5 mm de diâmetro × 6 mm), nos furos de 4,0 mm:

| Onde | Quantos |
|---|---|
| Cantos das duas cascas (parafusos das tampas) | 8 |
| Orelhas laterais da grade (fixação na casca) | 4 |
| Torres da grade (ventoinha) | 4 |
| Bandeja: 4 abas no fundo e 2 nervuras atrás | 6 |

Como colocar:

1. Ferro de solda a 220-240 °C, com uma ponta reservada só para isso.
2. Apoie o inserto reto no furo e deixe descer quase pelo próprio peso.
3. Pare quando ficar 0,2 mm abaixo da superfície; nivele com algo plano e espere
   esfriar antes de apertar parafusos.

Se os insertos do seu kit tiverem outra medida, ajuste `INS_D` e `INS_P` no
[`../cad/gabinete.py`](../cad/gabinete.py) e gere os STL de novo.
