# Passo a passo: publicar a 1.3.2 no GitHub (sem usar git)

Tudo é feito pelo site, arrastando arquivos.

## 1. Atualizar os arquivos do repositório
1. Descompacte o `PortMasterForwarder-repo-1.3.2.zip`.
2. No repositório, clique em **Add file > Upload files**.
3. Arraste o **conteúdo** da pasta descompactada (as pastas `src`, `docs`, `tests`, `scripts`, `launcher`... e os arquivos `README.md`, `CHANGELOG.md`...), **não a pasta em si**.
4. Escreva uma mensagem (ex.: `Release 1.3.2`) e clique em **Commit changes**.
5. Confira que `src/portmasterforwarder/__init__.py` diz `__version__ = "1.3.2"` e que o topo do `CHANGELOG.md` é `## [1.3.2]`.

> O envio pelo navegador **ignora pastas e arquivos ocultos**, então `.github/` não sobe. Crie os dois arquivos à mão:
> **Add file > Create new file**, digite `.github/workflows/release.yml` como nome, cole o conteúdo do arquivo `release.yml` que veio junto e faça o commit.
> Repita com `.github/workflows/ci.yml`. (Sem isso o GitHub Actions não roda. Se preferir, pule e anexe o `.exe` e os zips à mão no passo 2.)

## 2. Criar a release
1. Vá em **Releases > Draft a new release**.
2. Em **Choose a tag** digite `1.3.2` e clique em **Create new tag: 1.3.2 on publish**.
3. Título: `PortMasterForwarder 1.3.2`.
4. Cole o conteúdo de `RELEASE_NOTES_1.3.2.md` na descrição.
5. Arraste estes 6 arquivos para a área de anexos:
   - `PortMasterForwarder.exe` e `PortMasterForwarder.exe.sha256`
   - `PortMasterForwarder-1.3.2-knulli.zip` e `.sha256`
   - `PortMasterForwarder-1.3.2-darkos.zip` e `.sha256`
6. Clique em **Publish release**.

> Se as workflows estiverem criadas, publicar a tag `1.3.2` faz o Actions gerar e anexar os arquivos sozinho; nesse caso anexe só o que faltar para não duplicar.

## 3. Conferir
- Em **Releases > PortMasterForwarder 1.3.2** devem aparecer os 6 arquivos.
- Para conferir um download: no Windows, `certutil -hashfile PortMasterForwarder.exe SHA256` deve dar o mesmo valor do `.sha256`.
- O `.exe` e os zips não são assinados; o aviso do Windows SmartScreen é esperado.

## Lembretes
- Plataformas **testadas**: Knulli (RG35XX H) e dArkOS RE (R36S). Outros firmwares e aparelhos não foram testados; mantenha esse aviso na release.
- O projeto é **independente** e sem relação com o PortMaster.
