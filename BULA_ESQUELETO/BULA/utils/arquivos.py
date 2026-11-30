from pathlib import Path

PASTA = Path("database")


def preparar_arquivos():
    PASTA.mkdir(exist_ok=True)
    for nome in ["usuarios.txt", "medicamentos.txt", "horarios.txt"]:
        (PASTA / nome).touch(exist_ok=True)


def ler_registros(nome, campos):
    registros = []
    with (PASTA / nome).open("r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            valores = linha.strip().split(";")
            if len(valores) == len(campos):
                registros.append(dict(zip(campos, valores)))
    return registros


def salvar_registros(nome, registros, campos):
    with (PASTA / nome).open("w", encoding="utf-8") as arquivo:
        for registro in registros:
            linha = ";".join(registro[campo] for campo in campos)
            arquivo.write(linha + "\n")
