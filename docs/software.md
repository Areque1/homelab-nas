# Software

## 0. BIOS

Com monitor e teclado ligados, entre na BIOS (normalmente a tecla Del) e ajuste:

| Opção | Valor | Por quê |
|---|---|---|
| Restore on AC/Power Loss | Power On | o NAS religa sozinho quando a energia volta |
| SATA Mode | AHCI | padrão para Linux e para os HDs |
| Primary Graphics Adapter | Onboard | o vídeo integrado continua ativo sem monitor (o Jellyfin usa para converter vídeo) |
| Boot | SSD primeiro | depois da instalação, tire o pendrive da ordem de boot |
| Ventoinha do gabinete (SFAN) | modo automático, se houver | sobe a rotação com a temperatura; o conector é de 3 pinos, sem PWM |

Os nomes das opções mudam um pouco de placa para placa.

## 1. Ubuntu Server

1. Grave a imagem do Ubuntu Server LTS num pendrive.
2. Instale no **SSD de 120 GB**. Deixe os HDs sem formatar nesse passo, para
   não escolher o disco errado.
3. Marque a instalação do OpenSSH Server.
4. Depois da instalação, atualize:

   ```bash
   sudo apt update && sudo apt full-upgrade -y
   ```

5. Fixe o IP do NAS: no roteador, crie uma reserva de DHCP para o endereço MAC
   da placa de rede. Assim o endereço do painel e das pastas não muda.
   A ligação direta de 2,5 Gb/s usa outro IP: ver [`melhorias.md`](melhorias.md).

## 2. CasaOS

Instalação pelo script oficial (veja a versão atual em
<https://casaos.zimaspace.com/>):

```bash
curl -fsSL https://get.casaos.io | sudo bash
```

O painel abre em `http://<ip-do-servidor>` no navegador de outro computador da
rede.

## 3. HDs

- **Fase 1:** formate o HD de 4 TB (GPT, ext4) e monte pelo painel do CasaOS, em
  Armazenamento.
- **Fase 2:** coloque o segundo HD e use a opção de unir armazenamento
  (MergerFS) do CasaOS. O primeiro disco não é formatado.

Lembrete: MergerFS não protege contra a falha de um disco. Ver a seção
Armazenamento do [`README`](../README.md).

## 4. Apps

| App | Para quê |
|---|---|
| Jellyfin | servidor de mídia; ativar a aceleração VA-API (ver abaixo) |
| Samba | pastas compartilhadas na rede (SMB) |
| Pi-hole ou AdGuard Home | bloqueio de anúncios na rede |
| Tailscale ou WireGuard | acesso de fora de casa por VPN, sem abrir portas no roteador |

**Jellyfin no i5-3470:** o vídeo integrado (HD Graphics 2500) converte H.264, mas não
decodifica H.265 (HEVC), VP9 nem AV1. Converter esses formatos fica por conta da CPU,
que não deve dar conta de 4K. Prefira arquivos H.264 ou aparelhos que toquem o
formato original, sem conversão. Marque só H.264, MPEG-2 e VC-1 na aceleração.

## 5. Monitoramento dos discos e da temperatura

```bash
sudo apt install -y smartmontools lm-sensors
sudo sensors-detect --auto
sensors                         # temperatura da CPU
sudo smartctl -a /dev/sda       # saúde e temperatura do HD (troque sda por sdb...)
```

Confira de vez em quando:

- **Temperatura dos HDs:** abaixo de 45 °C. Acima disso, aumente a rotação da
  ventoinha da frente na BIOS, se ela permitir.
- **SMART:** os campos `Reallocated_Sector_Ct`, `Current_Pending_Sector` e
  `Offline_Uncorrectable` devem ficar em 0. Se começarem a subir, o disco está
  falhando: copie os dados e troque.
