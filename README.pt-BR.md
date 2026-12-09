# PortMasterForwarder (pt-BR)
**Seus jogos, bem organizados — agora direto no console.** Roda em **Tools** no Knulli e é controlado só pelos botões.

## Instalar
1. Baixe `PortMasterForwarder-<versão>-knulli.zip` em **Releases**.
2. Descompacte e copie a pasta **`roms`** para a partição **SHARE** do cartão (mesclar).
3. No console: *Menu → Game Settings → Update Gamelists*. O app aparece em **Tools**.

Opcional (versões do Minecraft MCPE): copie `roms/tools/PortMasterForwarder/extras/McpeLauncher.sh` para `roms/ports/`.

## dArkOS / dArkOS RE (experimental)
Baixe `PortMasterForwarder-<versão>-darkos.zip` e copie `PortMasterForwarder.sh` + a pasta `PortMasterForwarder` para `/opt/system/Tools`. Na 1ª vez o launcher instala o pygame (precisa de Wi-Fi). Detalhes em [docs/DARKOS.md](docs/DARKOS.md). **Ainda não foi executado em aparelho real pelo autor.**

## Novidades da 1.3.2
- Usa primeiro as informações e imagens que a lista da própria pasta `ports` (gamelist.xml) já tem; só busca na internet o que faltar. Imagem já configurada nunca é trocada.
- Escolha manualmente uma imagem da pasta `ports` (Windows: **Ports images...**; console: **Image from the games folder**).
- Menus em **Português (Brasil)**: *Options > Language* (Windows) ou menu START (console); vale após reiniciar.
- Corrigidos os ícones de PC e Android no tema Art Book Next do dArkOS.

## Controles
Lista: **←/→** categoria · **A** editar · **X** nova categoria · **Y** preencher vazios · **START** menu. Jogo: **←/→** fonte · **A** buscar · **X** digitar · **Y** limpar · **B** voltar.
Pastas de categoria que você já criou (ex.: `portandroid`) são detectadas sozinhas. Depois de **START → APPLY**, se a categoria não aparecer, reinicie o sistema.

> Edição para Windows (.exe) e demais informações: veja o [README.md](README.md).
> Testado somente no Knulli (RG35XX H); a edição dArkOS é experimental. Projeto independente, sem relação com o PortMaster. Documentação completa em [README.md](README.md).
