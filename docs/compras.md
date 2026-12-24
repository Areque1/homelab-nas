# Lista de compras

Peças do NAS, com o motivo de cada uma e o que conferir. A placa-mãe, o
processador, o cooler e a memória já foram comprados; o resto ainda não.

Os links da coluna **Link** foram levantados em 20/12/2026 e não garantem preço
nem estoque: confira antes de comprar e prefira anúncios vendidos e entregues
pela própria loja. "Busca ML" é uma busca no Mercado Livre, para itens baratos
com muitos vendedores. Linhas sem link ainda não têm anúncio escolhido.

## Estimativa de custo

Preços pesquisados em **20/12/2026**, sem frete. Os preços mudam bastante:
confira antes de comprar.

| Item | Preço estimado |
|---|---:|
| Placa-mãe, processador, cooler e memória (comprados) | R$ 376,46 |
| Ventoinha Noctua NF-A9 chromax.black | R$ 190 |
| PicoPSU 300 W | R$ 200 – 325 |
| Fonte chaveada 12 V 20 A (vendedor bem avaliado) | R$ 40 – 50 |
| SSD 120 GB | R$ 155 – 185 |
| PETG branco, 2 rolos de 1 kg | R$ 200 – 240 |
| Miudezas: insertos, parafusos, espaçadores, botão, jack DC, plugues, cabos SATA em 90°, cabo PP, cabo de força, prensa-cabos, pés | R$ 200 – 280 (estimativa) |
| **Subtotal sem os HDs** | **~R$ 1.350 – 1.650** |
| HD 4 TB CMR (WD Red Plus ou IronWolf), fase 1 | R$ 1.450 – 1.750 |
| **Total da fase 1 (1 HD)** | **~R$ 2.800 – 3.400** |
| Segundo HD de 4 TB, fase 2 | R$ 1.450 – 1.750 |
| **Total com os 2 HDs** | **~R$ 4.250 – 5.150** |

- **HDs:** são a maior parte do custo. Os preços encontrados foram de R$ 799,
  em agregadores citando a KaBuM e provavelmente de uma oferta antiga, a
  R$ 1.749,90 na Amazon. Vale esperar promoções e evitar vendedor parceiro sem
  reputação.
- **Fora da conta:** pendrive, monitor, teclado, cabo de rede e ferro de solda
  (seção 5), o nobreak opcional (~R$ 350 a 500) e as
  [melhorias futuras](melhorias.md).
- **Energia:** ligado 24 horas, o NAS gasta ~25-35 W, cerca de 22 kWh por mês,
  algo perto de R$ 20 por mês na conta de luz.

Onde dá para economizar (~R$ 150):

- **Ventoinha:** uma ventoinha preta genérica de 92 mm PWM custa ~R$ 30 a 50,
  em vez de R$ 190. Faz um pouco mais de barulho.
  A placa-mãe só tem um conector de 3 pinos para ela, sem controle PWM: a
  ventoinha de 4 pinos funciona, mas pode girar sempre na rotação máxima.

## 1. Filamento e insumos de impressão

| Item | Por que | Link |
|---|---|---|
| Filamento 3D X-full PETG 1 kg, 1,75 mm | aguenta ~75-80 °C e imprime sem impressora fechada | |
| Filamento Voolt3D PETG 1 kg, 1,75 mm (alternativa) | bom enrolamento e medida estável para os encaixes das paredes |[Amazon (branco)](https://www.amazon.com.br/Filamento-PETG-Branco-Dental-1kg/dp/B09HMVW7G5) |
| Conjunto de insertos roscados M3 (150 peças) | o gabinete e a capa da fonte usam 31, de **M3 × 6 mm com 4,5 mm de diâmetro**; entram com ferro de solda comum |[busca ML](https://lista.mercadolivre.com.br/insertos-roscados-m3) |

O gabinete ([`../cad/`](../cad/)) gasta cerca de **1 kg de PETG branco**, e a capa da
fonte, mais ~245 g. Compre **2 rolos de 1 kg** da mesma marca e cor.
Prefira branco fosco ou acetinado, que esconde melhor as linhas de camada nos
frisos.

**Não use PLA:** ele amolece perto de 55-60 °C e empena com o calor contínuo dos
discos e da placa ligados 24 horas.

## 2. Placa-mãe, CPU, memória, refrigeração e energia

| Item | Por que | Link |
|---|---|---|
| **Placa-mãe TGT H61-T** (comprada, R$ 133,00) | LGA 1155, 170 × 190 mm, 2 slots DDR3 (até 16 GB), 4 SATA, 1 PCIe x16 e 1 M.2 |[manual](https://drivers.pichau.com.br/tgt/manual/TGT-H61-T.pdf) |
| **Intel Core i5-3470** tray (comprado, R$ 103,62) | 4 núcleos, 3,2 a 3,6 GHz, 77 W, com vídeo integrado | |
| **Cooler Hawin VC-120** (comprado, R$ 15,64) | 124 × 124 × 68 mm, serve no LGA 1155, 80 W segundo as lojas |[Pichau](https://www.pichau.com.br/cooler-para-processador-hawin-vc-120-120mm-preto-hwn-vc120-bk) |
| **Memória TGT Galadius X 8 GB** DDR3 1600 (comprada, R$ 124,20) | usada com um pente de 4 GB que já tinha: 12 GB | |
| RGEEK 1106 PicoPSU DC-ATX 12 V 300 W | substitui a fonte ATX, encaixa direto no conector de 24 pinos |[Mercado Livre](https://produto.mercadolivre.com.br/MLB-2611411524-fonte-pico-dc-12v-300w-24-pin-atxmini-itx-psu-_JM) |
| Fonte chaveada 12 V 20 A 240 W bivolt | sobra corrente na linha de 12 V para a partida de dois HDs ao mesmo tempo |[Mercado Livre](https://www.mercadolivre.com.br/fonte-chaveada-estabilizada-12v-20a-240w-bivolt/p/MLB45596759) |
| Plugue P4 macho 5,5x2,5 mm (2 unidades) | um no cabo da fonte (entra no jack da traseira), outro no cabo interno até a PicoPSU |[busca ML](https://lista.mercadolivre.com.br/plugue-p4-macho-5,5x2,5) |
| Cabo PP 2 × 1,5 mm² (~2 m) e cabo de força com 3 pinos (com terra) | ligação da fonte chaveada; cabo redondo para o prensa-cabo vedar, e fio fino esquenta nos picos de ~10 A |[cabo PP](https://lista.mercadolivre.com.br/cabo-pp-2x1,5mm) · [cabo de força](https://lista.mercadolivre.com.br/cabo-de-forca-tripolar) |

Antes de comprar:

- **Placa-mãe:** ao chegar, faça as conferências do
  [`montagem.md`](montagem.md) **antes de imprimir**. Confira se o espelho de I/O
  veio na caixa.
- **Cooler:** os 80 W ficam muito perto dos 77 W do i5-3470. Serve para um NAS, que
  passa a maior parte do tempo parado, mas acompanhe a temperatura em uso pesado.
  O processador tray não traz pasta térmica: veja se veio com o cooler.
- **Memória 8 GB + 4 GB:** funciona, com parte da memória fora do dual channel. Se
  os pentes tiverem velocidades diferentes, os dois rodam na do mais lento. O
  pente de 4 GB precisa ser DDR3 de **desktop** (DIMM, ~133 mm de comprimento): o
  de notebook (SO-DIMM, ~68 mm) não encaixa na placa.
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
- **Portas SATA:** a TGT H61-T tem 4, todas SATA 2.0 pelo manual (algumas
  lojas anunciam 6 Gb/s). Os HDs não perdem velocidade com isso.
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
| Parafuso M3 × 8 cabeça panela + arruela | 2 | espelho cego ou suporte do PCIe, na traseira |[busca ML](https://lista.mercadolivre.com.br/parafuso-m3x8) |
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
| Pasta térmica | só se o cooler não trouxer |

## 6. Opcional

- **Nobreak** de 600 VA ou mais: queda de energia no meio de uma gravação pode
  corromper arquivos. Mesmo sem nobreak, configure a BIOS para religar sozinha
  quando a energia voltar (ver [`software.md`](software.md)).

## 7. Melhorias futuras

Nenhum destes itens é necessário agora. O motivo de cada um e a instalação estão em
[`melhorias.md`](melhorias.md). Preços vistos em 23/12/2026, sem frete.

| Item | Qtd | Onde vai | Preço | Link |
|---|:---:|---|---:|---|
| Placa de rede PCYES LC2500-1P (2,5 Gb/s, PCIe x1, com espelho low profile) | 1 | slot PCIe do NAS | R$ 127 – 134 |[KaBuM](https://www.kabum.com.br/produto/923288/placa-de-rede-2-5g-rj45-pci-e-x1-pcyes-lc2500-1p) |
| Adaptador UGREEN CM648 (USB-C para RJ45, 2,5 Gb/s) | 1 | notebook | R$ 160 – 190 |[Mercado Livre](https://www.mercadolivre.com.br/adaptador-usb-ugreen-usbc-para-rj45-giga-25gbps-cm648/up/MLBU4504029920) |
| Cabo de rede Cat5e ou Cat6 | 1 | direto do NAS ao notebook | — | |
| Parafuso M3 × 6 cabeça panela + arruela | 1 | aba da placa de rede no `pci-suporte` | — |o mesmo do SSD |
| Memória 8 GB DDR3 1600 | 1 | no lugar do pente de 4 GB | ~R$ 124 (o que paguei no TGT Galadius X) | |

Total aproximado: **R$ 410 a 450**, sem o segundo HD.
