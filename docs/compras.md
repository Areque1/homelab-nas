# Lista de compras

Peças escolhidas para o NAS, com o motivo de cada uma e o que conferir antes
de comprar.

Os links da coluna **Link** foram levantados em 20/12/2026 e não garantem preço
nem estoque: confira antes de comprar e prefira anúncios vendidos e entregues
pela própria loja. "Busca ML" é uma busca no Mercado Livre, para itens baratos
com muitos vendedores. Linhas sem link ainda não têm anúncio escolhido.

## Estimativa de custo

Preços pesquisados em **20/12/2026**, sem frete. Os preços mudam bastante:
confira antes de comprar.

| Item | Preço estimado |
|---|---:|
| Kit B85 Mini-ITX + i5-4670 + 16 GB (AliExpress, com imposto de importação) | R$ 450 – 650 |
| Cooler Noctua NH-L9i | R$ 390 – 520 |
| Ventoinha Noctua NF-A9 chromax.black | R$ 190 |
| PicoPSU 300 W | R$ 200 – 325 |
| Fonte chaveada 12 V 20 A (vendedor bem avaliado) | R$ 40 – 50 |
| SSD 120 GB | R$ 155 – 185 |
| PETG branco, 2 rolos de 1 kg | R$ 200 – 240 |
| Miudezas: insertos, parafusos, espaçadores, botão, jack DC, plugues, cabos SATA em 90°, cabo PP, cabo de força, prensa-cabos, pés | R$ 200 – 280 (estimativa) |
| **Subtotal sem os HDs** | **~R$ 1.800 – 2.450** |
| HD 4 TB CMR (WD Red Plus ou IronWolf), fase 1 | R$ 1.450 – 1.750 |
| **Total da fase 1 (1 HD)** | **~R$ 3.300 – 4.200** |
| Segundo HD de 4 TB, fase 2 | R$ 1.450 – 1.750 |
| **Total com os 2 HDs** | **~R$ 4.700 – 5.900** |

- **Kit do AliExpress:** o anúncio está em euro (~€ 64 a € 74). Acima de US$ 50
  entra o imposto de importação; o valor final só aparece no carrinho.
- **HDs:** são mais da metade do custo. Os preços encontrados foram de R$ 799,
  em agregadores citando a KaBuM e provavelmente de uma oferta antiga, a
  R$ 1.749,90 na Amazon. Vale esperar promoções e evitar vendedor parceiro sem
  reputação.
- **Fora da conta:** pendrive, monitor, teclado, cabo de rede e ferro de solda
  (seção 5), e o nobreak opcional (~R$ 350 a 500).
- **Energia:** ligado 24 horas, o NAS gasta ~25-35 W, cerca de 22 kWh por mês,
  algo perto de R$ 20 por mês na conta de luz.

Onde dá para economizar (~R$ 300 a 400):

- **Ventoinha:** uma ventoinha preta genérica de 92 mm PWM custa ~R$ 30 a 50,
  em vez de R$ 190. Faz um pouco mais de barulho.
- **Cooler:** há coolers baixos para LGA 1150 por cerca de metade do preço (por
  exemplo, ID-Cooling IS-40X, ~45 mm). Confira a altura exata e o suporte a
  LGA 1150 antes de comprar: o limite no gabinete é de 52 mm acima da placa.
- **Cooler do kit:** se o kit vier com cooler e ele tiver até 52 mm de altura,
  serve por enquanto.

## 1. Filamento e insumos de impressão

| Item | Por que | Link |
|---|---|---|
| Filamento 3D X-full PETG 1 kg, 1,75 mm | aguenta ~75-80 °C e imprime sem impressora fechada | |
| Filamento Voolt3D PETG 1 kg, 1,75 mm (alternativa) | bom enrolamento e medida estável para os encaixes das paredes |[Amazon (branco)](https://www.amazon.com.br/Filamento-PETG-Branco-Dental-1kg/dp/B09HMVW7G5) |
| Conjunto de insertos roscados M3 (150 peças) | o gabinete e a capa da fonte usam 28, de **M3 × 6 mm com 4,5 mm de diâmetro**; entram com ferro de solda comum |[busca ML](https://lista.mercadolivre.com.br/insertos-roscados-m3) |

O gabinete ([`../cad/`](../cad/)) gasta cerca de **850 g de PETG branco**.
Compre **2 rolos de 1 kg** da mesma marca e cor: um rolo só deixa ~150 g de
sobra, o que não basta para reimprimir a casca de trás (~195 g) se ela falhar.
Prefira branco fosco ou acetinado, que esconde melhor as linhas de camada nos
frisos.

**Não use PLA:** ele amolece perto de 55-60 °C e empena com o calor contínuo dos
discos e da placa ligados 24 horas.

## 2. Placa-mãe, CPU, memória, refrigeração e energia

| Item | Por que | Link |
|---|---|---|
| Placa-mãe ASRock H81M-ITX | Mini-ITX 17x17 cm, LGA 1150, até 16 GB DDR3 | |
| Kit Mini-ITX B85 + i5-4670 + 16 GB DDR3 1600 (alternativa, o do vídeo) | placa, CPU e memória por menos de R$ 450 no AliExpress, com estoque no Brasil |[AliExpress (busca; lojas JINGSHA)](https://www.aliexpress.com/w/wholesale-i5-4670.html) |
| **Cooler Noctua NH-L9i** (versão para LGA 1150/1155/1156) | 37 mm de altura com a ventoinha; cabe com folga nos 54,7 mm livres do gabinete e é silencioso |[Amazon](https://www.amazon.com.br/Cooler-Processador-CPU-Noctua-NH-L9i/dp/B009VCAJ7W) |
| RGEEK 1106 PicoPSU DC-ATX 12 V 300 W | substitui a fonte ATX, encaixa direto no conector de 24 pinos |[Mercado Livre](https://produto.mercadolivre.com.br/MLB-2611411524-fonte-pico-dc-12v-300w-24-pin-atxmini-itx-psu-_JM) |
| Fonte chaveada 12 V 20 A 240 W bivolt | sobra corrente na linha de 12 V para a partida de dois HDs ao mesmo tempo |[Mercado Livre](https://www.mercadolivre.com.br/fonte-chaveada-estabilizada-12v-20a-240w-bivolt/p/MLB45596759) |
| Plugue P4 macho 5,5x2,5 mm (2 unidades) | um no cabo da fonte (entra no jack da traseira), outro no cabo interno até a PicoPSU |[busca ML](https://lista.mercadolivre.com.br/plugue-p4-macho-5,5x2,5) |
| Cabo PP 2 × 1,5 mm² (~2 m) e cabo de força com 3 pinos (com terra) | ligação da fonte chaveada; cabo redondo para o prensa-cabo vedar, e fio fino esquenta nos picos de ~10 A |[cabo PP](https://lista.mercadolivre.com.br/cabo-pp-2x1,5mm) · [cabo de força](https://lista.mercadolivre.com.br/cabo-de-forca-tripolar) |

Antes de comprar:

- **Kit upgrade:** confirme se a placa do anúncio é **Mini-ITX** (17x17 cm). Se
  for Micro-ATX (24,4x24,4 cm), o gabinete muda de tamanho. Pergunte ao
  vendedor se o **espelho de I/O** vem junto: placas avulsas de kit às vezes
  vêm sem ele. Sem o espelho, a abertura traseira fica com frestas.
- **Cooler:** compre o **NH-L9i** comum, que traz suporte para LGA 1150. O
  NH-L9i-17xx é só para LGA 1700 e **não serve**. Para um NAS, que passa a
  maior parte do tempo parado, ele dá conta do i5 (84 W). Em uso pesado e
  contínuo, ele trabalha perto do limite. Um cooler mais alto, de até ~47 mm,
  também cabe no gabinete.
- **PicoPSU:** a placa precisa do conector de 24 pinos **e** do P4 de 4 pinos
  da CPU; confira se o modelo traz o cabo do P4 e quantos cabos SATA de energia
  ele tem. Confira também o plugue de entrada (5,5x2,5 mm ou bloco de 4 pinos)
  antes de comprar o plugue da fonte.
- **Fonte chaveada:** é de caixa aberta, com borne de 127/220 V exposto. Ela
  fica fora do gabinete principal, dentro da capa impressa
  ([`../cad/`](../cad/)), com terra ligado. A capa foi desenhada para uma fonte
  de **215 × 115 × 50 mm com os bornes numa das pontas**, o formato mais comum da
  fonte de 12 V 20 A. Confira as medidas do anúncio; se forem outras, a capa é
  gerada de novo com as medidas certas.
- **Consumo:** parado, o NAS puxa uns 25-35 W (~3 A em 12 V). Nos picos (CPU no
  máximo + HDs girando) chega perto de 120 W (~10 A). Fios, plugues e o jack da
  traseira precisam aguentar esses 10 A.

## 3. Armazenamento

| Item | Por que | Link |
|---|---|---|
| SSD 120 GB SATA 2,5" Hawking | separa Ubuntu Server, CasaOS e containers dos arquivos; vendido com retirada na Truedata (Av. Djalma Batista, Manaus) | |
| SSD Kingston A400 120 GB (alternativa) | marca conhecida, com 12 meses de garantia | [Pichau](https://www.pichau.com.br/ssd-kingston-a400-120gb-2-5-tlc-nand-sata-iii-sa400s37-120g) · [KaBuM](https://www.kabum.com.br/produto/85196) |
| 2x HD Seagate Exos 7E10 4 TB 3,5" SATA (CMR) | linha enterprise, feito para ficar ligado 24/7 | |
| 2x HD Seagate IronWolf 4 TB ou WD Red Plus 4 TB (alternativa, CMR) | linha NAS de 5400 RPM: menos calor, menos ruído e menos consumo na PicoPSU |WD Red Plus: [Amazon](https://www.amazon.com.br/HDD-PLUS-PARA-SERVIDOR-24X7/dp/B0BDXSK2K7) · [KaBuM](https://www.kabum.com.br/produto/515941/hd-3-5-polegadas-wd-red-plus-4tb-sata-iii-256mb-cache); IronWolf: [Pichau](https://www.pichau.com.br/hd-seagate-ironwolf-4tb-3-5-5400-rpm-sata-iii-6gb-s-cache-256mb-st4000vn006) · [KaBuM](https://www.kabum.com.br/produto/1051740/hd-seagate-ironwolf-4tb-nas-3-5-sata-3-5400rpm-st4000vn006) |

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

## 4. Gabinete: peças e parafusos

Para montar o gabinete de [`../cad/`](../cad/) (passo a passo em
[`montagem.md`](montagem.md)):

| Item | Qtd | Onde vai | Link |
|---|:---:|---|---|
| Ventoinha 92 × 92 × 25 mm, 12 V, 4 pinos PWM, **preta** (ex.: Noctua NF-A9 chromax.black) | 1 | atrás da grade, puxando ar para os HDs; preta dá contraste atrás da grade branca |[Amazon](https://www.amazon.com.br/Noctua-NF-A9-PWM-chromax-Black-Swap-silenciosa/dp/B07ZHF2BPB) |
| Botão metálico de 12 mm, contato momentâneo (volta sozinho), com fios | 1 | grade frontal → pinos PWR_SW; termine os fios num conector Dupont fêmea de 2 vias, ou compre o botão com cabo para placa-mãe |[busca ML](https://lista.mercadolivre.com.br/botao-metalico-12mm-pulsador) |
| Jack DC fêmea de painel 5,5 × 2,5 mm, **de pelo menos 10 A** (furo de 11 a 12 mm) | 1 | traseira → entrada da PicoPSU; os mais simples aguentam só 3-5 A e esquentam, confira na ficha |[busca ML](https://lista.mercadolivre.com.br/jack-dc-femea-painel-10a) |
| Cabos SATA de dados com um conector em 90° | 3 | 2 HDs + SSD |[busca ML](https://lista.mercadolivre.com.br/cabo-sata-90-graus) |
| Divisor (splitter) de energia SATA | 1 | se a PicoPSU tiver menos de 3 saídas SATA |[busca ML](https://lista.mercadolivre.com.br/splitter-sata-energia) |
| Espaçador de latão M3 × 6 mm, macho-fêmea | 4 | placa-mãe na bandeja |[busca ML](https://lista.mercadolivre.com.br/espacador-latao-m3-macho-femea) |
| Porca M3 | 4 | trava dos espaçadores, embutida na bandeja |[busca ML](https://lista.mercadolivre.com.br/porca-m3) |
| Parafuso M3 × 5 com arruela (ou os que vêm com a placa) | 4 | placa-mãe nos espaçadores |[busca ML](https://lista.mercadolivre.com.br/parafuso-m3x5) |
| Parafuso M3 × 8 escareado | 18 | tampas (8), grade (4), fundo (4) e traseira (2) da bandeja |[busca ML](https://lista.mercadolivre.com.br/parafuso-m3x8-cabeca-chata) |
| Parafuso M3 × 30 + arruela | 4 | ventoinha |[busca ML](https://lista.mercadolivre.com.br/parafuso-m3x30) |
| Parafuso M3 × 6 cabeça panela | 4 | SSD na bandeja |[busca ML](https://lista.mercadolivre.com.br/parafuso-m3x6) |
| Parafuso 6-32 × 1/4" (parafuso padrão de HD) | 8 | HDs nos trilhos |[busca ML](https://lista.mercadolivre.com.br/parafuso-hd-6-32) |
| Pé de borracha adesivo, 10 a 11 mm | 4 | rebaixos do fundo |[busca ML](https://lista.mercadolivre.com.br/pe-de-borracha-adesivo-10mm) |
| Espelho de I/O metálico | 1 | vem com a placa-mãe; encaixa na traseira |vem com a placa |

Capa da fonte chaveada:

| Item | Qtd | Onde vai | Link |
|---|:---:|---|---|
| Prensa-cabo PG9 (cabos de 4 a 8 mm) | 1 | entrada do cabo de força |[busca ML](https://lista.mercadolivre.com.br/prensa-cabo-pg9) |
| Prensa-cabo PG11 (cabos de 5 a 10 mm) | 1 | saída do cabo de 12 V |[busca ML](https://lista.mercadolivre.com.br/prensa-cabo-pg11) |
| Parafuso M3 × 8 escareado | 6 | pés da capa (insertos já contados acima) |o mesmo do gabinete |
| Pé de borracha adesivo, 10 a 11 mm | 4 | rebaixos dos pés da capa |o mesmo do gabinete |

## 5. Para a instalação (pode ser emprestado)

| Item | Para quê |
|---|---|
| Ferro de solda com ponta reservada | colocar os insertos e soldar os fios do jack DC |
| Pendrive de 8 GB ou mais | gravar o instalador do Ubuntu Server |
| Monitor com HDMI (ou VGA/DVI, conforme a placa) e teclado USB | instalação e ajustes da BIOS; depois o NAS fica sem monitor |
| Cabo de rede Cat5e ou Cat6 | ligar o NAS ao roteador; Wi-Fi não serve para NAS |
| Pasta térmica | só se o cooler não trouxer (o NH-L9i já vem com a NT-H1) |

## 6. Opcional

- **Nobreak** de 600 VA ou mais: queda de energia no meio de uma gravação pode
  corromper arquivos. Mesmo sem nobreak, configure a BIOS para religar sozinha
  quando a energia voltar (ver [`software.md`](software.md)).
