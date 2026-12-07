# Auditoria de pranchas BIM

Antes de emitir um pacote de desenhos, como encontrar uma prancha sem revisão ou duas plantas com o mesmo número? Este programa lê uma tabela CSV e indica a linha de cada pendência. Funciona fora do Revit, com Python 3.8+ e sua biblioteca padrão.

## Experimente

Salve a tabela fictícia abaixo como `exemplo.csv` em UTF-8. Ao usar uma tabela exportada do seu modelo, ajuste os cabeçalhos e o separador conforme o exemplo.

```csv
numero;titulo;revisao
E-101;Iluminação;A
e-101;Tomadas;
```

```sh
python auditar.py exemplo.csv
```

```text
Linha 3: revisao vazio
Linha 3: número repetido (primeira ocorrência na linha 2)
Pendências: 2
```

O auditor ignora maiúsculas e espaços nas extremidades ao comparar números. Considera cada linha uma prancha do mesmo pacote de emissão. O código de saída é 0 para uma tabela sem pendências, 1 quando há itens para revisar e 2 quando a leitura falha.
