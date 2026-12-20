# Homelab NAS caseiro (gabinete impresso em 3D + CasaOS)

Servidor NAS e homelab compacto: placa Intel Mini-ITX de 4ª geração, gabinete
impresso em PETG, alimentação por PicoPSU com fonte externa de 12 V e
**Ubuntu Server + CasaOS** para gerenciar arquivos, mídia e containers.

| Meta | Valor |
|---|---|
| Plataforma | Mini-ITX LGA 1150 (H81/B85) + Core i5 de 4ª geração |
| Memória | 16 GB DDR3 (2x 8 GB, dual channel) |
| Sistema | SSD SATA de 120 GB, separado dos dados |
| Dados | 4 TB na fase 1, 8 TB na fase 2 (2x HD 3,5" de 4 TB, CMR) |
| Energia | PicoPSU 12 V + fonte chaveada externa 12 V / 20 A |
| Gabinete | desenho próprio impresso em PETG, 138 × 214 × 192 mm (5,7 L) → [`cad/`](cad/) |

Vídeo de referência (inspiração do visual do gabinete):
<https://www.youtube.com/watch?v=0SWVslcWwMs>

## Estado

- [x] Escolha das peças → [`docs/compras.md`](docs/compras.md)
- [ ] Compra das peças
- [x] Gabinete para 2 HDs, no visual do vídeo → [`cad/`](cad/) (STL prontos para a Ender-3 V3 KE)
- [ ] Conferir furos, I/O e altura do cooler com a placa na mão → [`docs/montagem.md`](docs/montagem.md)
- [ ] Impressão → [`docs/impressao.md`](docs/impressao.md)
- [ ] Montagem → [`docs/montagem.md`](docs/montagem.md)
- [x] Capa para a fonte chaveada de 12 V → [`cad/`](cad/) (confirmar as medidas da fonte antes de imprimir)
- [ ] Instalação do Ubuntu Server e do CasaOS → [`docs/software.md`](docs/software.md)
- [ ] Fase 2: segundo HD e união dos discos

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

A placa tem 4 portas SATA (2 SATA3 e 2 SATA2): o SSD vai numa SATA3 e os HDs
podem ir nas SATA2 sem perder velocidade.

## Lista de materiais (resumo)

| Categoria | Componente | Especificação | Qtd |
| :--- | :--- | :--- | :---: |
| **Placa-mãe** | Mini-ITX LGA 1150 (H81 / B85) | 17x17 cm, pelo menos 3 portas SATA | 1 |
| **Processador** | Intel Core i5-4570 / i5-4670 | 4 núcleos, vídeo integrado (Quick Sync) | 1 |
| **Memória** | DDR3 1600 MHz | 2x 8 GB (16 GB dual channel) | 1 kit |
| **Refrigeração** | Noctua NH-L9i (LGA 1150) + ventoinha de 92 mm | cooler de 37 mm; ventoinha nos HDs | 1 + 1 |
| **Fonte interna** | PicoPSU DC-ATX | 12 V, 24 pinos + P4 de 4 pinos da CPU | 1 |
| **Fonte externa** | Fonte chaveada 12 V | 20 A / 240 W bivolt + plugue P4 5,5x2,5 mm | 1 |
| **Disco do sistema** | SSD SATA 2,5" | 120 GB | 1 |
| **Discos de dados** | HD 3,5" SATA CMR (NAS / enterprise) | 4 TB (1 na fase 1, 1 na fase 2) | 2 |
| **Filamento** | PETG 1,75 mm | ~1,1 kg com a capa da fonte, tudo branco | 2 rolos de 1 kg |
| **Fixação** | 28 insertos M3 × 6 + parafusos M3 e 6-32 | lista completa em `docs/compras.md` | 1 kit |
| **Acessórios** | Botão de 12 mm, jack DC de painel, cabos SATA em 90° | | 1 |

Modelos, lojas e observações de cada peça: [`docs/compras.md`](docs/compras.md).

## Software

1. **Sistema:** Ubuntu Server LTS, sem interface gráfica.
2. **Painel e apps:** [CasaOS](https://casaos.zimaspace.com/)
   - **Jellyfin:** servidor de mídia na rede local (usa o Quick Sync do i5 para
     converter vídeo).
   - **Samba:** pastas compartilhadas na rede (SMB).
   - **MergerFS:** união dos HDs na fase 2.
   - **Docker:** containers extras (Pi-hole ou AdGuard Home, Tailscale ou WireGuard).

Passo a passo: [`docs/software.md`](docs/software.md).

## Estrutura do repositório

```
homelab-nas/
├── README.md
├── LICENSE           # CC BY 4.0
├── cad/
│   ├── gabinete.py   # modelo paramétrico do gabinete (gera os STL e confere encaixes)
│   ├── capa_fonte.py # capa da fonte chaveada de 12 V
│   ├── stl/          # peças prontas para imprimir
│   └── previas/      # imagens do gabinete
├── docs/
│   ├── compras.md    # peças, lojas e cuidados na compra
│   ├── impressao.md  # configuração da Ender-3 V3 KE e insertos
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
