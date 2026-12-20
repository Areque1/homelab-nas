# Montagem

Ordem para montar o gabinete de [`../cad/`](../cad/). Antes de começar, coloque
todos os insertos (ver [`impressao.md`](impressao.md)). A lista de parafusos e
peças está em [`compras.md`](compras.md).

![Vista explodida](../cad/previas/explodido.png)

## 0. Conferir antes de imprimir as peças grandes

Com a placa-mãe na mão:

- [ ] **Furos da placa:** imprima só a `bandeja.stl` (ou meça) e apoie a placa:
  os 4 furos da placa devem cair sobre os 4 furos da bandeja.
- [ ] **Altura do cooler e da PicoPSU:** com a PicoPSU encaixada no conector de
  24 pinos, nenhuma peça pode passar de **52 mm** acima da placa. Se passar, use
  um adaptador de 24 pinos em 90° ou aumente `W` no `gabinete.py`.
- [ ] **I/O:** meça a posição das portas traseiras da placa ao longo da borda.
  O gabinete centraliza a abertura de 158,75 mm na borda de 170 mm da placa. Se
  a sua placa tiver as portas deslocadas, ajuste `IO_OFFSET_Z` e gere a
  `casca-tras.stl` de novo.

## 1. Grade frontal

1. Passe o botão de 12 mm pelo furo da grade, pela frente, e aperte a porca por
   trás.
2. Prenda a ventoinha de 92 mm nas 4 torres, com o ar entrando pela grade (a
   seta de fluxo apontando para dentro do gabinete). Use parafusos M3 × 30 com
   arruela.

## 2. Bandeja

1. **Espaçadores da placa:** passe os 4 espaçadores de latão M3 × 6 mm
   (macho-fêmea) pelo lado da placa e prenda com porca M3 no lado dos HDs. A
   porca fica embutida no sextavado.
2. **SSD:** encoste o SSD no lado dos HDs, abaixo do trilho de baixo, com o
   conector para trás. Prenda com 4 parafusos M3 × 6 pelo lado da placa, nos
   rasgos.
3. **HDs:** cada HD entra de lado entre os trilhos, com a **placa de circuito
   (face de baixo do HD) virada para a bandeja** e os conectores para trás. Prenda
   com 2 parafusos 6-32 no trilho de cima e 2 no de baixo, pelos rasgos.
4. Ligue os cabos SATA de dados e de energia nos HDs e no SSD antes de seguir.
   Conectores em 90° ajudam: atrás dos HDs ficam uns 27 mm até a parede.
   Passe os cabos para o lado da placa pelas duas aberturas da bandeja.

## 3. Placa-mãe

1. Fora do gabinete, monte o processador, a pasta térmica, o cooler e as
   memórias na placa.
2. Encaixe o espelho de I/O metálico por dentro da casca de trás.
3. Parafuse a placa nos espaçadores (4 parafusos M3 com arruela).
4. Encaixe a PicoPSU no conector de 24 pinos e ligue o cabo de 4 pinos da CPU.
5. Ligue os cabos SATA na placa, a ventoinha num conector de ventoinha da placa
   e o botão nos pinos **PWR_SW** do painel frontal.

## 4. Fechar o gabinete

1. Encaixe a grade na casca da frente, por trás. As orelhas da grade ficam junto
   às abas laterais. Prenda com 4 parafusos M3 × 8 escareados, de fora para dentro
   pela aba lateral. Eles ficam escondidos sob as tampas.
2. Coloque a bandeja com tudo montado sobre a casca de trás. A borda de trás da
   bandeja encosta na parede de trás e as portas saem pela abertura do I/O.
3. Encaixe a casca da frente: os 3 pinos entram nos furos da casca de trás.
4. Por baixo, aperte os 4 parafusos M3 × 8 do fundo da bandeja. Na traseira,
   aperte os 2 parafusos M3 × 8 da bandeja.
5. **Energia:** passe o jack DC pelo furo da traseira e aperte a porca por
   dentro. Solde no jack um pedaço curto de fio 1,5 mm² com um plugue P4 macho
   na outra ponta e encaixe na entrada da PicoPSU. Confira a polaridade com o
   multímetro antes de ligar: **positivo no pino central** nas duas pontas. Na
   fonte chaveada, ligue o cabo PP 2 × 1,5 mm² nos bornes V+ e V− e ponha o outro
   plugue P4 macho na ponta.
6. Coloque as tampas: a fechada do lado dos HDs (esquerda, vendo de frente) e a
   ventilada do lado da placa (direita). Cada uma leva 4 parafusos M3 × 8
   escareados nos cantos.
7. Cole os 4 pés de borracha nos rebaixos do fundo.

## 5. Capa da fonte

![Capa da fonte](../cad/previas/capa-fonte.png)

Faça isto com a fonte **desligada da tomada**.

1. Coloque os insertos nas 4 colunas da luva (`fonte-capa`) e nas 2 colunas da
   tampa dos bornes (`fonte-bornes`).
2. Monte os prensa-cabos na tampa dos bornes: o PG9 (cabo de força) e o PG11
   (cabo de 12 V), com a porca por dentro.
3. Passe os cabos pelos prensa-cabos e ligue nos bornes da fonte:
   - **cabo de força:** fase e neutro em L e N, e o **fio terra no borne ⏚**;
   - **cabo de 12 V:** positivo em V+ e negativo em V−.
   Confira se a chave 127/220 V da fonte (se houver) está na tensão da sua
   tomada. Aperte os prensa-cabos: puxando o cabo, ele não pode mexer nos
   bornes.
4. Apoie a fonte sobre os dois pés, com os bornes para o lado do pé maior. O
   batente do pé maior encosta na ponta dos bornes.
5. Encaixe a lingueta da tampa dos bornes na luva e desça as duas juntas sobre a
   fonte. As colunas laterais centralizam a fonte.
6. Por baixo, aperte os 6 parafusos M3 × 8 escareados (4 no pé maior, 2 no pé
   menor) e cole os 4 pés de borracha.
7. Deixe a capa num lugar com ar em volta: o ar entra por baixo e sai pelos
   rasgos de cima e pela abertura da ponta. Não cubra o topo.

## 6. Primeira ligação

- [ ] Primeiro teste com as tampas abertas: o ventilador da frente gira, a placa
  liga pelo botão e a BIOS mostra o SSD e os 2 HDs.
- [ ] Depois de 30 minutos ligado e fechado, confira as temperaturas no Ubuntu:
  HDs abaixo de 45 °C (`sudo smartctl -A /dev/sdX`) e CPU abaixo de 80 °C em uso
  normal (`sensors`).
- [ ] Se os HDs passarem de 45 °C, ajuste a curva da ventoinha na BIOS para
  girar mais rápido.
