# Passo a passo: publicar a atualização 1.0.4 no GitHub (com o .exe)

> Há dois caminhos para o `.exe`: (A) o **`PortMasterForwarder.exe` já compilado** que acompanha este pacote (v1.0.4, testado com `--self-test`), ou
> (B) deixar o **GitHub Actions** compilá-lo ao enviar a tag `1.0.4` (recomendado: sai de um Windows limpo, junto com o zip do Knulli e os SHA-256).
> Se usar o caminho A, anexe manualmente `PortMasterForwarder.exe` e `.sha256` em *Edit release > Attach binaries*.

## 0. Antes de começar
- Tenha o repositório clonado no PC e o Git instalado. Descompacte `PortMasterForwarder-repo.zip` em uma pasta qualquer (a pasta `PortMasterForwarder` dentro dele é a **versão nova**).
- Faça uma cópia de segurança do seu repositório atual (ou confie no histórico do Git).

## 1. Criar uma branch de trabalho
```powershell
cd C:\caminho\do\seu\repositorio
git checkout main
git pull
git checkout -b release-1.0.4
```

## 2. Substituir os arquivos pela versão nova
O comando abaixo deixa a pasta do repositório **idêntica** à versão nova (apaga o que não existe mais, **sem mexer na pasta `.git`**):
```powershell
robocopy "C:\caminho\do\zip\PortMasterForwarder" "C:\caminho\do\seu\repositorio" /MIR /XD .git
```
(`robocopy` mostra um código de saída 1 a 3 quando copiou arquivos: isso é normal.) Se preferir, apague tudo menos `.git` e cole os arquivos novos.

## 3. Conferir (opcional, recomendado)
```powershell
py -3 -m pip install -r requirements-dev.txt
py -3 -m unittest discover -s tests
py -3 -m ruff check src tests
```
Deve terminar com `OK` e `All checks passed!`. A versão está em `src/portmasterforwarder/__init__.py` (`1.0.4`) e no topo do `CHANGELOG.md`.

## 4. Commit e envio
```powershell
git add -A
git commit -m "Release 1.0.4: gamepad edition, remove forwarder / delete game / delete categories"
git push -u origin release-1.0.4
```
Abra o Pull Request no GitHub e faça o merge em `main` (o CI roda os testes). Ou, se publica direto: `git checkout main`, `git merge release-1.0.4`, `git push origin main`.

## 5. Criar a tag (isto dispara a release e o .exe)
```powershell
git checkout main
git pull
git tag -a 1.0.4 -m "PortMasterForwarder 1.0.4"
git push origin 1.0.4
```
A tag pode ser `1.0.4` ou `v1.0.4`; o workflow confere se ela é igual à versão do código e **falha** se forem diferentes.

## 6. Acompanhar e conferir
1. No GitHub: aba **Actions > Release**. Três etapas: `Build PortMasterForwarder.exe` (Windows), `Build the Knulli zip` e `Publish the GitHub release`.
2. Quando terminar, abra **Releases > PortMasterForwarder 1.0.4**. Devem estar os 4 arquivos:
   - `PortMasterForwarder.exe` e `PortMasterForwarder.exe.sha256`
   - `PortMasterForwarder-1.0.4-knulli.zip` e `PortMasterForwarder-1.0.4-knulli.zip.sha256`
3. Edite as notas se quiser. O texto padrão já avisa: **testado só no Knulli** e **projeto independente, sem relação com o PortMaster**.

## 7. Testar antes de divulgar
- **Windows:** baixe o `.exe` num PC limpo. O Windows pode mostrar "O Windows protegeu o computador" (o arquivo não é assinado): *Mais informações > Executar assim mesmo*. Confira o hash: `certutil -hashfile PortMasterForwarder.exe SHA256`.
- **Knulli:** descompacte o zip e copie a pasta **`roms`** para a partição SHARE (mesclar). No console: *Menu > Game Settings > Update Gamelists*; o programa aparece em **Tools**.

## 8. Se o workflow falhar
- Leia o erro em Actions, corrija, faça commit e **mova a tag**:
  ```powershell
  git tag -d 1.0.4
  git push origin :refs/tags/1.0.4
  git tag -a 1.0.4 -m "PortMasterForwarder 1.0.4"
  git push origin 1.0.4
  ```
- Plano B (sem Actions): em um Windows rode `packaging\build_exe.bat` (gera `dist\PortMasterForwarder.exe`) e `bash scripts/build_release.sh` (gera o zip do Knulli); depois anexe os arquivos à release em **Edit release > Attach binaries**.

## 9. Como os usuários atualizam
- **Windows:** trocar o `.exe` pelo novo. As configurações ficam em `%APPDATA%\PortMasterForwarder` e são mantidas.
- **Knulli:** copiar a pasta `roms` do zip por cima (mesclar). As configurações ficam em `roms/tools/PortMasterForwarder/data/`, que o zip não contém, então são mantidas.

## O que há de novo na 1.0.4
Edição gamepad (roda no console), remover forwarder, apagar jogo, apagar categorias, edição de nome/ícone de categoria, salvar um jogo reescreve os metadados, descoberta automática de pastas de categoria, correções de estabilidade. Detalhes em `CHANGELOG.md`.
