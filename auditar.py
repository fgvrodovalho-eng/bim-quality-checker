"""Audita tabelas de pranchas em CSV (UTF-8, separador ponto e vírgula)."""
import argparse
import csv
from pathlib import Path


def auditar(arquivo):
    leitor = csv.DictReader(arquivo, delimiter=";", strict=True)
    campos = ("numero", "titulo", "revisao")
    if not leitor.fieldnames or not set(campos).issubset(leitor.fieldnames):
        raise ValueError("Cabeçalho esperado: numero;titulo;revisao")
    if len(set(leitor.fieldnames)) != len(leitor.fieldnames):
        raise ValueError("Cabeçalho contém colunas duplicadas")

    primeira_linha = {}
    pendencias = []
    for registro in leitor:
        linha = leitor.line_num
        if None in registro:
            raise ValueError(f"Linha {linha}: há mais valores que colunas")
        for campo in campos:
            if not (registro[campo] or "").strip():
                pendencias.append(f"Linha {linha}: {campo} vazio")
        numero = (registro["numero"] or "").strip().casefold()
        if numero:
            if numero in primeira_linha:
                origem = primeira_linha[numero]
                pendencias.append(f"Linha {linha}: número repetido (primeira ocorrência na linha {origem})")
            else:
                primeira_linha[numero] = linha
    return pendencias


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as arquivo:
            pendencias = auditar(arquivo)
    except (OSError, ValueError, csv.Error) as erro:
        parser.exit(2, f"Falha na leitura: {erro}\n")
    for pendencia in pendencias:
        print(pendencia)
    print(f"Pendências: {len(pendencias)}")
    return int(bool(pendencias))


if __name__ == "__main__":
    raise SystemExit(main())
