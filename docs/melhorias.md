# Melhorias futuras

Nada aqui é necessário para o NAS funcionar. O gabinete já sai preparado para a
placa de rede, então nenhuma peça precisa ser reimpressa.

| Melhoria | Onde vai | Ganho |
|---|---|---|
| Placa de rede PCYES LC2500-1P (2,5 Gb/s, PCIe x1) | NAS | rede até 2,5x mais rápida que a da placa-mãe |
| Adaptador UGREEN CM648 (USB-C para RJ45, 2,5 Gb/s) | notebook (Lenovo LOQ) | o notebook também passa a 2,5 Gb/s |
| Segundo pente de 8 GB DDR3 1600 no lugar do de 4 GB | NAS | 16 GB em dual channel, o máximo da placa |
| Segundo HD de 4 TB (fase 2) | NAS | 8 TB, ou cópia do primeiro disco |

## Rede de 2,5 Gb/s

### O que esperar

- A velocidade só sobe se **as duas pontas** forem de 2,5 Gb/s: a placa no NAS e o
  adaptador no notebook, ligados direto por um cabo ou por um switch com portas de
  2,5 Gb/s. Passando por um roteador gigabit, tudo volta a 1 Gb/s.
- O limite prático é de ~280 MB/s, contra ~115 MB/s da rede gigabit. Um HD de
  5400 RPM lê perto de 180 MB/s, então **o HD passa a ser o limite** nas cópias
  grandes.

### NAS: PCYES LC2500-1P

- **Chip:** Realtek RTL8125B, segundo a
  [KaBuM](https://www.kabum.com.br/produto/923288/placa-de-rede-2-5g-rj45-pci-e-x1-pcyes-lc2500-1p).
  O Ubuntu Server atual já tem o driver (`r8169`).
- **Slot:** a TGT H61-T só tem um slot, o PCIe x16. A placa x1 funciona nele, e o slot
  fica ocupado.
- **Espelho:** use o **low profile**, que vem na caixa. O de altura normal não cabe.

Instalação, com o NAS desligado da tomada:

1. Tire as tampas, solte os parafusos da bandeja (4 no fundo e 2 na traseira) e
   afaste a casca de trás. A aba do espelho atravessa a parede, então a placa não
   entra só pela lateral.
2. Troque o espelho da placa de rede pelo low profile e encaixe a placa no slot x16.
3. Tire o `pci-espelho-cego` da traseira.
4. Recoloque a casca de trás, passando a aba do espelho pelo rasgo e a porta RJ45
   pela janela.
5. Prenda o `pci-suporte` por fora com os mesmos 2 parafusos M3 × 8, sem apertar.
   Encoste-o embaixo da aba e aperte.
6. Prenda a aba no suporte com 1 parafuso M3 × 6 com arruela. Não force: se a aba
   ficar fora de posição, ajuste a altura do suporte.

Confira no Ubuntu:

```bash
lspci | grep -i ethernet          # deve listar a RTL8125
ip -br link                       # nome da interface, por exemplo enp1s0
sudo ethtool enp1s0 | grep Speed  # 2500Mb/s com o cabo ligado
```

### Notebook: UGREEN CM648

Uma unidade, só no notebook. **Não use no NAS:** as portas USB da TGT H61-T são todas
USB 2.0 (480 Mb/s), o que deixaria o adaptador mais lento que a rede gigabit da
própria placa.

### Ligação direta entre os dois

Sem um switch de 2,5 Gb/s, ligue um cabo Cat5e ou melhor da PCYES até o UGREEN. A
porta gigabit da placa-mãe continua no roteador, para a internet e o CasaOS. Como não
há roteador nesse cabo, use IPs fixos numa faixa diferente da rede da casa:

| Ponta | IP | Máscara | Gateway |
|---|---|---|---|
| NAS (PCYES) | 10.10.10.1 | 255.255.255.0 | vazio |
| Notebook (UGREEN) | 10.10.10.2 | 255.255.255.0 | vazio |

No NAS, crie `/etc/netplan/60-rede-2g5.yaml`, com o nome da sua interface:

```yaml
network:
  version: 2
  ethernets:
    enp1s0:
      dhcp4: false
      addresses: [10.10.10.1/24]
```

```bash
sudo chmod 600 /etc/netplan/60-rede-2g5.yaml
sudo netplan try    # desfaz sozinho se a conexão cair
```

No notebook, abra as pastas por `\\10.10.10.1`: pelo IP antigo, os arquivos continuam
passando pela rede gigabit. Para medir, rode `iperf3 -s` no NAS e
`iperf3 -c 10.10.10.1` no notebook. O esperado é perto de 2,35 Gb/s.

## Memória: 16 GB

Troque o pente de 4 GB por outro de 8 GB DDR3 1600 (1,5 V, sem ECC), de preferência
igual ao TGT Galadius X. Os 16 GB são o máximo da placa.

## Fase 2: segundo HD

Ver [`software.md`](software.md), seção 3, e a seção Armazenamento do
[`README`](../README.md).
