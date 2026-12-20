# Gabinete do NAS (desenho próprio)

Gabinete em pé para placa **Mini-ITX**, **2 HDs de 3,5"**, **1 SSD de 2,5"**,
ventoinha de 92 mm e PicoPSU com fonte externa de 12 V. Medidas externas:
**138 × 214 × 192 mm** (5,7 L). Todas as peças cabem na mesa da
**Creality Ender-3 V3 KE** (220 × 220 × 240 mm).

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
| [`stl/`](stl/) | peças prontas, já na posição de impressão |
| [`previas/`](previas/) | imagens geradas a partir do modelo |

| Peça | Tamanho na mesa (mm) | PETG |
|---|---|---:|
| `casca-frente.stl` | 138 × 192 × 112 | ~165 g |
| `casca-tras.stl` | 138 × 192 × 107 | ~195 g |
| `tampa-esquerda.stl` (lado dos HDs, fechada) | 172 × 198 × 3 | ~115 g |
| `tampa-direita.stl` (lado do cooler, ventilada) | 172 × 198 × 3 | ~95 g |
| `grade-frontal.stl` | 126 × 180 × 12 | ~55 g |
| `bandeja.stl` (placa-mãe, HDs e SSD) | 186 × 175 × 65 | ~220 g |

![Peças na posição de impressão](previas/pecas.png)

## Como fica por dentro

![Vista explodida](previas/explodido.png)

- **Lado esquerdo:** os 2 HDs ficam deitados de lado, um ao lado do outro, presos
  em trilhos com rasgos longos. Qualquer posição de furo lateral serve. Entre os
  HDs há um vão de 7 mm para o ar passar.
- **No meio:** a bandeja vertical. Os HDs e o SSD ficam de um lado, e a placa-mãe
  do outro, sobre espaçadores de latão de 6 mm.
- **Lado direito:** a placa-mãe com os componentes virados para a tampa
  ventilada. Sobram **54,7 mm** acima da placa (51,7 mm junto às bordas da tampa).
- **Frente:** a grade com a ventoinha de 92 mm puxando ar para os HDs e a placa,
  e o botão de 12 mm.
- **Traseira:** a abertura padrão do espelho de I/O (158,75 × 44,45 mm), com a
  parede afinada a 1,2 mm para o espelho metálico encaixar. Também ficam ali o
  jack DC, a saída de ar dos HDs e 2 parafusos da bandeja.
- **SSD:** fica preso na bandeja, abaixo dos HDs.

![Por dentro, sem as tampas](previas/interno.png)

## O que o script confere

O `gabinete.py` só termina sem erro se todas as conferências passarem:

- cada peça cabe na mesa da Ender-3 V3 KE;
- nenhuma peça impressa colide com outra;
- nenhuma peça colide com os componentes: HDs e seus conectores, SSD, placa,
  espaço do cooler e da PicoPSU (52 mm acima da placa), portas de I/O,
  ventoinha, botão, jack DC e espaçadores;
- há material em volta dos 4 furos da placa-mãe e de todos os insertos
  (parede de pelo menos 1,5 mm).

## Gerar de novo

```bash
python3 -m venv .venv
.venv/bin/pip install -r cad/requirements.txt
.venv/bin/python cad/gabinete.py           # refaz cad/stl/ e mostra as conferências
.venv/bin/python cad/gabinete.py --montado # também salva stl/montagem.stl, só para ver montado
```

Parâmetros que você pode precisar ajustar, no topo do `gabinete.py`:

| Parâmetro | Padrão | Quando mudar |
|---|---|---|
| `IO_OFFSET_Z` | 0 | se as portas da placa não ficarem centralizadas na abertura do I/O |
| `INS_D`, `INS_P` | 4,0 / 6,8 mm | se os insertos do seu kit não forem M3 × 6 mm com 4,5 mm de diâmetro |
| `COMP_ALT` | 52 mm | altura do cooler ou da PicoPSU acima da placa; acima de 54 mm o gabinete precisa ficar mais largo (`W`) |
| `BOTAO_D` | 12,2 mm | se o botão não for de 12 mm |
| `DC_D` | 11,5 mm | furo do jack DC de painel que você comprar |

## Medidas usadas

- **Mini-ITX:** placa de 170 × 170 mm. Furos C (0; 0), F (154,94; 22,86),
  H (0; 156,82) e J (154,94; 156,82), com o furo C a 6,35 mm da borda esquerda e
  a 10,16 mm da borda do I/O. Fonte: desenho mecânico do *Thin Mini-ITX System
  Design Guide* da Intel, figura 5-1.
- **HD de 3,5":** 147 × 101,6 × 26,1 mm, com furos laterais a 6,35 mm da face de
  baixo (SFF-8301).
- **SSD de 2,5":** 100 × 69,85 × 7 mm, com furos inferiores a 76,6 × 61,72 mm
  (SFF-8201). Os furos da bandeja são rasgos de ±4 mm.

A posição exata do I/O varia um pouco de placa para placa. Antes de imprimir a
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
