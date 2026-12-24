# Homelab NAS caseiro (gabinete impresso em 3D + CasaOS)

Servidor NAS e homelab compacto: Core i5 de 3ª geração numa placa Micro-ATX
curta, gabinete impresso em PETG, alimentação por PicoPSU com fonte externa de
12 V e **Ubuntu Server + CasaOS** para gerenciar arquivos, mídia e containers.

| Meta | Valor |
|---|---|
| Plataforma | TGT H61-T (LGA 1155, 170 × 190 mm) + Core i5-3470 |
| Memória | 12 GB DDR3 (8 GB + 4 GB) |
| Sistema | SSD SATA de 120 GB, separado dos dados |
| Dados | 4 TB na fase 1, 8 TB na fase 2 (2x HD 3,5" de 4 TB, CMR) |
| Energia | PicoPSU 12 V + fonte chaveada externa 12 V / 20 A |
| Gabinete | desenho próprio impresso em PETG, 168 × 214 × 216 mm (7,8 L) → [`cad/`](cad/) |

Vídeo de referência (inspiração do visual do gabinete):
<https://www.youtube.com/watch?v=0SWVslcWwMs>

## Estado

- [x] Escolha das peças → [`docs/compras.md`](docs/compras.md)
- [x] Compra da placa-mãe, do processador, do cooler e da memória
- [ ] Compra das demais peças
- [x] Gabinete para 2 HDs e a placa TGT H61-T, no visual do vídeo → [`cad/`](cad/) (STL prontos para a Ender-3 V3 KE)
- [ ] Conferir furos, I/O, slot PCIe e altura do cooler com a placa na mão → [`docs/montagem.md`](docs/montagem.md)
- [ ] Impressão → [`docs/impressao.md`](docs/impressao.md)
- [ ] Montagem → [`docs/montagem.md`](docs/montagem.md)
- [x] Capa para a fonte chaveada de 12 V → [`cad/`](cad/) (confirmar as medidas da fonte antes de imprimir)
- [ ] Instalação do Ubuntu Server e do CasaOS → [`docs/software.md`](docs/software.md)
- [ ] Fase 2: segundo HD e união dos discos
- [ ] Rede de 2,5 Gb/s e 16 GB de memória → [`docs/melhorias.md`](docs/melhorias.md)

## Armazenamento

- **Sistema e containers:** 1x SSD SATA 120 GB. O Ubuntu, o CasaOS e os dados
  dos containers ficam aqui; se o sistema quebrar, os HDs não são tocados.
- **Dados, fase 1:** 1x HD 3,5" de 4 TB.
- **Dados, fase 2:** +1x HD 3,5" de 4 TB. Os dois discos aparecem como uma pasta
  só de 8 TB pelo MergerFS (recurso de "unir armazenamento" do CasaOS), sem
  formatar o primeiro disco.

> **MergerFS não é RAID nem backup.** Ele só junta os discos numa pasta. Se um
> HD morrer, os arquivos que estavam nele se perdem (os do outro continuam). O
> que não pode ser perdido precisa de cópia em outro lugar.
>
> Alternativa: usar o segundo HD como cópia do primeiro (rsync agendado ou
> RAID 1). O espaço útil fica em 4 TB, mas os dados sobrevivem à falha de um
> disco.

Os HDs precisam ser **CMR**. Muitos discos baratos de 4 TB (Seagate Barracuda,
WD Blue, WD Red sem "Plus") usam SMR, que fica muito lento em gravações longas
e não serve para NAS.

A placa tem 4 portas SATA, todas SATA 2.0 segundo o manual (~280 MB/s na
prática). Não limita os HDs, e para o sistema o SSD continua rápido o bastante.

## Lista de materiais (resumo)

| Categoria | Componente | Especificação | Qtd |
| :--- | :--- | :--- | :---: |
| **Placa-mãe** | TGT H61-T (LGA 1155, chipset H61) | 170 × 190 mm, 4 SATA, 1 PCIe x16, 1 M.2 | 1 |
| **Processador** | Intel Core i5-3470 | 4 núcleos, 3,2 a 3,6 GHz, vídeo integrado (Quick Sync) | 1 |
| **Memória** | DDR3 1600 MHz | 1x 8 GB (TGT Galadius X) + 1x 4 GB | 1 + 1 |
| **Refrigeração** | Hawin VC-120 + ventoinha de 92 mm | cooler de 68 mm de altura; ventoinha nos HDs | 1 + 1 |
| **Fonte interna** | PicoPSU DC-ATX | 12 V, 24 pinos + P4 de 4 pinos da CPU | 1 |
| **Fonte externa** | Fonte chaveada 12 V | 20 A / 240 W bivolt + plugue P4 5,5x2,5 mm | 1 |
| **Disco do sistema** | SSD SATA 2,5" | 120 GB | 1 |
| **Discos de dados** | HD 3,5" SATA CMR (NAS / enterprise) | 4 TB (1 na fase 1, 1 na fase 2) | 2 |
| **Filamento** | PETG 1,75 mm | ~1,3 kg com a capa da fonte, tudo branco | 2 rolos de 1 kg |
| **Fixação** | 31 insertos M3 × 6 + parafusos M3 e 6-32 | lista completa em `docs/compras.md` | 1 kit |
| **Acessórios** | Botão de 12 mm, jack DC de painel, cabos SATA em 90° | | 1 |

Modelos, lojas e observações de cada peça: [`docs/compras.md`](docs/compras.md).

## Software

1. **Sistema:** Ubuntu Server LTS, sem interface gráfica.
2. **Painel e apps:** [CasaOS](https://casaos.zimaspace.com/)
   - **Jellyfin:** servidor de mídia na rede local. O Quick Sync do i5-3470
     converte H.264, mas não H.265 (HEVC): ver [`docs/software.md`](docs/software.md).
   - **Samba:** pastas compartilhadas na rede (SMB).
   - **MergerFS:** união dos HDs na fase 2.
   - **Docker:** containers extras (Pi-hole ou AdGuard Home, Tailscale ou WireGuard).

Passo a passo: [`docs/software.md`](docs/software.md).

## Melhorias futuras

- **Rede de 2,5 Gb/s:** placa PCYES LC2500-1P no NAS e adaptador USB-C UGREEN
  CM648 no notebook. O gabinete já sai com a abertura para a placa.
- **Memória:** trocar o pente de 4 GB por um de 8 GB (16 GB em dual channel).
- **Segundo HD de 4 TB** (fase 2).

Detalhes, limites e passo a passo: [`docs/melhorias.md`](docs/melhorias.md).

## Estrutura do repositório

```
homelab-nas/
├── README.md
├── LICENSE           # CC BY 4.0
├── cad/
│   ├── gabinete.py   # modelo paramétrico do gabinete (gera os STL e confere encaixes)
│   ├── capa_fonte.py # capa da fonte chaveada de 12 V
│   ├── previas.py    # refaz as imagens do gabinete
│   ├── stl/          # peças prontas para imprimir
│   └── previas/      # imagens do gabinete
├── docs/
│   ├── compras.md    # peças, lojas e cuidados na compra
│   ├── impressao.md  # configuração da Ender-3 V3 KE e insertos
│   ├── melhorias.md  # rede de 2,5 Gb/s, memória e fase 2
│   ├── montagem.md   # passo a passo da montagem
│   └── software.md   # instalação do Ubuntu Server e do CasaOS
└── midia/            # fotos da montagem
```

## Licença

[CC BY 4.0](LICENSE): pode imprimir, modificar e redistribuir, inclusive para
vender, desde que dê o crédito ao projeto
([Areque1/homelab-nas](https://github.com/Areque1/homelab-nas)), indique o que
mudou e mantenha o link da licença.

O visual do gabinete foi inspirado no vídeo de referência, mas nenhum arquivo ou
medida do modelo do vídeo foi usado.
