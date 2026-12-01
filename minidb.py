import contextlib
import sys

from SQLRunner.config import Database, Cache
from SQLRunner.sqlrunner import Catalogo, ErroSemantico, ErroSintaxe, analisa, executa

MSG_INIT_DB = """\
==========================
MiniDb - Modo Interativo
Regras de uso :
    ° Digite um comando SQL por linha
      Exemplo : SELECT * FROM tabela;
    ° Para sair digite "exit" ou "quit"
==========================
"""
PROMPT = "MiniDb> "

def main():
    if len(sys.argv) != 2:
        print("uso: python minidb.py arquivo.db < consultas.sql", file=sys.stderr)
        sys.exit(1)

    for fluxo in (sys.stdin, sys.stdout, sys.stderr):
        fluxo.reconfigure(encoding="utf-8")

    nome = sys.argv[1]
    if nome.endswith(".db"):
        nome = nome[:-3]

    saida = sys.stdout

    with contextlib.redirect_stdout(sys.stderr):
        database = Database(nome)
        cache = Cache(database)
        catalogo = Catalogo(cache)

        interativo = sys.stdin.isatty()
        
        if interativo:
            print(MSG_INIT_DB, file=saida, flush=True)

        while True:
            if interativo:
                print(PROMPT, end="", file=saida, flush=True)
            linha = sys.stdin.readline()
            if not linha:
                break
            comando = linha.strip()
            if comando.lower().rstrip(";") in ("exit", "quit"):
                break
            if not comando or comando.startswith("--"):
                continue
            try:
                resultado = executa(analisa(comando), catalogo, cache)
                cache.descarrega()
            except (ErroSintaxe, ErroSemantico, RuntimeError, NotImplementedError) as erro:
                resultado = f"ERRO: {erro}"
            print(resultado, file=saida, flush=True)

        cache.descarrega()


if __name__ == "__main__":
    main()
