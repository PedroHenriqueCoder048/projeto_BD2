
# SQLRunner
## Objetivo

Esse projeto tem o objetivo de criar um programa que execute A linguagem SQL(Structured Query Languege) e através disso entender como funciona os mecanismos da execução do sql por baixo dos panos, e aplicar conhecimentos de algoritmos de busca , ordenação , arvores b+ e orientação a objetos.

## Tecnologias usadas
- Python 
- Git e GitHub

## Relatórios do projeto
Os relatórios do projeto podem ser buscados na pasta reports e cada arquivos estaá na estrutura .txt informando o dia que foi feito.

## Como rodar o projeto na minha máquina

- Ativar ambiente virtual
    - windows 
    ```
    .venv\Scripts\activate

    python -m venv .venv

    ```

    - linux

    ```

    python3 -m venv .venv

    source .venv\Scripts\bin

    ```

- Instalar dependências

```
pip install -r requirements.txt

```

- Rodar na minha máquina 

**Windows (PowerShell)**
```powershell
Remove-Item demo.db -ErrorAction SilentlyContinue
Get-Content demo_join.sql | python minidb.py demo.db 2>$null
```

**Linux / macOS**
```bash
rm -f demo.db
python3 minidb.py demo.db < demo_join.sql 2>/dev/null
```

- Testes

**Windows (PowerShell)**
```powershell
python -m pytest testes -v
```

**Linux / macOS**
```bash
python3 -m pytest testes -v
```

- abrir no sql
```bash
python minidb.py .\demo.db
```

- sair do modo interativo do sql
```bash
exit
quit
```
