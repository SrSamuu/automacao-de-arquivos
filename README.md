# Organizador de arquivos

Quem trabalha com suporte já viu uma pasta de Downloads com centenas de arquivos misturados: prints, PDFs, planilhas, instaladores, fotos, tudo junto. Encontrar algo ali demora. Criei este script para organizar isso sem precisar mover arquivo por arquivo.

Ele verifica a extensão de cada arquivo e o move para uma pasta com o nome do tipo: Imagens, Documentos, Planilhas, Apresentações, Mídia, Compactados, Programas. O que não se encaixa em nenhuma categoria vai para Outros.

O ponto principal: ele nunca apaga nada, apenas move. E se já existir um arquivo com o mesmo nome na pasta de destino, ele não sobrescreve — salva como `arquivo (1).pdf`, por exemplo.

Primeiro, execute em simulação para ver o que ele faria:

```bash
python3 organizador.py ~/Downloads --dry-run
```

Será exibida uma lista como esta:

```
print-erro.png -> Imagens/ (moveria)
relatorio.pdf -> Documentos/ (moveria)
planilha.xlsx -> Planilhas/ (moveria)
```

Se estiver correto, execute sem o `--dry-run` para mover de fato:

```bash
python3 organizador.py ~/Downloads
```

Também é possível guardar um relatório do que foi feito:

```bash
python3 organizador.py ~/Downloads --relatorio relatorio.txt
```

É necessário apenas Python 3, sem instalar nada. Funciona com qualquer pasta, não apenas Downloads — basta informar o caminho. Recomendo sempre executar o `--dry-run` antes, principalmente na primeira vez em uma pasta que você não quer desorganizar.
