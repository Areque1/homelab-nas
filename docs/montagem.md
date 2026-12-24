# Montagem

Ordem para montar o gabinete de [`../cad/`](../cad/). Antes de começar, coloque
todos os insertos (ver [`impressao.md`](impressao.md)). A lista de parafusos e
peças está em [`compras.md`](compras.md).

![Vista explodida](../cad/previas/explodido.png)

## 0. Conferir antes de imprimir as peças grandes

Com a placa-mãe na mão:

- [ ] **Tamanho:** a borda das portas traseiras deve ter 190 mm, e a outra, 170 mm.
- [ ] **Furos da placa:** meça entre centros: 157,5 mm ao longo das portas e
  154,9 mm na profundidade. Depois imprima só a `bandeja.stl` e apoie a placa: os 4
  furos devem cair sobre os 4 furos da bandeja.
- [ ] **Slot PCIe:** meça da borda da placa do lado da CPU (a oposta ao slot) até o
  centro do slot. O modelo usa **182,6 mm**. Se der mais de 1 mm de diferença,
  ajuste `SLOT_U` no `gabinete.py` e gere os STL de novo.
- [ ] **Altura do cooler:** até 68 mm acima da placa, montado. Até 80 mm cabe, mas
  com pouco espaço para o ar entrar.
- [ ] **Memória:** confira se os pentes cabem embaixo do cooler, que avança sobre
  parte dos slots. O modelo não confere isso.
- [ ] **PicoPSU:** encaixada no conector de 24 pinos, ela não pode passar de 52 mm
  acima da placa nem encostar no cooler.
- [ ] **I/O:** encaixe o espelho metálico nas portas e veja se ele começa ~2,4 mm
  além da borda da placa do lado da CPU. Se não, ajuste `IO_OFFSET_Z`.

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
5. Ligue os cabos SATA na placa, a ventoinha da frente no conector **SFAN**, o
   cooler no **CFAN**
   e o botão nos pinos **PWR_SW** do painel frontal.
6. Sem placa de rede, feche a abertura do PCIe com o `pci-espelho-cego`, por fora,
   com 2 parafusos M3 × 8. Com placa de rede, siga o
   [`melhorias.md`](melhorias.md) antes de fechar o gabinete.

## 4. Fechar o gabinete

1. Encaixe a grade na casca da frente, por trás. As orelhas da grade ficam junto
   às abas laterais. Prenda com 4 parafusos M3 × 8 escareados, de fora para dentro
   pela aba lateral. Eles ficam escondidos sob as tampas.
2. Coloque a bandeja com tudo montado sobre a casca de trás. A borda de trás da
   bandeja encosta na parede de trás e as portas saem pela abertura do I/O.
3. Encaixe a casca da frente: os 4 pinos entram nos furos da casca de trás.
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
  liga pelo botão e a BIOS mostra o SSD e o HD (os 2 HDs, na fase 2).
- [ ] Depois de 30 minutos ligado e fechado, confira as temperaturas no Ubuntu:
  HDs abaixo de 45 °C (`sudo smartctl -A /dev/sdX`) e CPU abaixo de 80 °C em uso
  normal (`sensors`).
- [ ] Se os HDs passarem de 45 °C, veja se a BIOS permite aumentar a
  rotação da ventoinha da frente.
