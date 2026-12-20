# Software

## 1. Ubuntu Server

1. Grave a imagem do Ubuntu Server LTS num pendrive.
2. Instale no **SSD de 120 GB**. Deixe os HDs sem formatar nesse passo, para
   não escolher o disco errado.
3. Marque a instalação do OpenSSH Server.
4. Depois da instalação, atualize:

   ```bash
   sudo apt update && sudo apt full-upgrade -y
   ```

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
| Jellyfin | servidor de mídia; ativar a aceleração por hardware Intel Quick Sync (QSV/VA-API) |
| Samba | pastas compartilhadas na rede (SMB) |
| Pi-hole ou AdGuard Home | bloqueio de anúncios na rede |
| Tailscale ou WireGuard | acesso de fora de casa por VPN, sem abrir portas no roteador |
