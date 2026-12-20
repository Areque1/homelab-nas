# Lista de compras

Peças escolhidas para o NAS, com o motivo de cada uma e o que conferir antes
de comprar. A coluna **Link** fica para preencher com o anúncio usado.

## 1. Filamento e insumos de impressão

| Item | Por que | Link |
|---|---|---|
| Filamento 3D X-full PETG 1 kg, 1,75 mm | aguenta ~75-80 °C e imprime sem impressora fechada | |
| Filamento Voolt3D PETG 1 kg, 1,75 mm (alternativa) | bom enrolamento e medida estável para os encaixes das paredes | |
| Conjunto de insertos roscados M3 de 12 mm (150 peças) | fixam placa-mãe, HDs e tampas com parafusos M3; entram com ferro de solda comum | |

Um rolo de 1 kg sobra para o gabinete Mini-ITX com o suporte de dois HDs de
3,5" (~700 g). **Não use PLA:** ele amolece perto de 55-60 °C e empena com o
calor contínuo dos discos e da placa ligados 24 horas.

## 2. Placa-mãe, CPU, memória, refrigeração e energia

| Item | Por que | Link |
|---|---|---|
| Placa-mãe ASRock H81M-ITX | Mini-ITX 17x17 cm, LGA 1150, até 16 GB DDR3 | |
| Kit upgrade LGA 1150: i5 de 4ª geração + 8 ou 16 GB + cooler (alternativa) | placa, CPU, memória e cooler numa compra só | |
| Cooler Master i30 | cooler compacto, dá conta do i5 ligado o tempo todo | |
| RGEEK 1106 PicoPSU DC-ATX 12 V 300 W | substitui a fonte ATX, encaixa direto no conector de 24 pinos | |
| Fonte chaveada 12 V 20 A 240 W bivolt | sobra corrente na linha de 12 V para a partida de dois HDs ao mesmo tempo | |
| Plugue P4 macho 5,5x2,5 mm | liga a saída da fonte chaveada à entrada da PicoPSU | |

Antes de comprar:

- **Kit upgrade:** confirme se a placa do anúncio é **Mini-ITX** (17x17 cm). Se
  for Micro-ATX (24,4x24,4 cm), o gabinete muda de tamanho.
- **Cooler:** confirme a altura do cooler escolhido e desenhe o gabinete com
  folga acima dele. O cooler do kit pode bastar.
- **PicoPSU:** a placa precisa do conector de 24 pinos **e** do P4 de 4 pinos
  da CPU; confira se o modelo traz o cabo do P4 e quantos cabos SATA de energia
  ele tem. Confira também o plugue de entrada (5,5x2,5 mm ou bloco de 4 pinos)
  antes de comprar o plugue da fonte.
- **Fonte chaveada:** é de caixa aberta, com borne de 127/220 V exposto. Ela
  fica fora do gabinete principal ou numa capa impressa fechada, com terra
  ligado.

## 3. Armazenamento

| Item | Por que | Link |
|---|---|---|
| SSD 120 GB SATA 2,5" Hawking | separa Ubuntu Server, CasaOS e containers dos arquivos; vendido com retirada na Truedata (Av. Djalma Batista, Manaus) | |
| 2x HD Seagate Exos 7E10 4 TB 3,5" SATA (CMR) | linha enterprise, feito para ficar ligado 24/7 | |
| 2x HD Seagate IronWolf 4 TB ou WD Red Plus 4 TB (alternativa, CMR) | linha NAS de 5400 RPM: menos calor, menos ruído e menos consumo na PicoPSU | |

Compre um HD na fase 1 e o segundo na fase 2, de preferência o mesmo modelo.
O Exos gira a 7200 RPM: é mais rápido, mas esquenta e faz mais barulho; os de
5400 RPM combinam melhor com um gabinete fechado de PETG e uma fonte pequena.

Antes de comprar:

- **CMR, não SMR:** confira o modelo exato na ficha do fabricante. Seagate
  Barracuda, WD Blue e WD Red (sem "Plus") de 4 TB costumam ser SMR, que fica
  muito lento em gravações longas e não serve para NAS.
- **Portas SATA:** a ASRock H81M-ITX tem 2 SATA3 e 2 SATA2. SSD na SATA3; os
  HDs podem ir nas SATA2 sem perda. Se a placa vier no kit, conte as portas.
- **Energia:** cada HD puxa ~2 A no 12 V ao começar a girar (~5 A os dois); a
  fonte de 20 A sobra. Confira quantos conectores SATA de energia a PicoPSU
  tem e use o divisor se faltar.

## Itens que faltam escolher

- Botão de power de 12 ou 16 mm (contato momentâneo, NA).
- Divisor (splitter) de energia SATA, se a PicoPSU tiver menos saídas que discos.
- Ventoinha de 80 ou 120 mm, 12 V, soprando nos HDs.
- Parafusos M3 de comprimentos variados (6, 8, 10 e 12 mm).
