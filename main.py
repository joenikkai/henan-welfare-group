import subprocess
from seed import seed
from pathlib import Path
from sys import argv, executable, exit

from seed import seed

ROOT = Path(__file__).resolve().parent


def sql():
    (ROOT / "sql").mkdir(exist_ok=True)
    subprocess.run(
        [executable, "-m", "jupyter", "nbconvert", "--to", "notebook",
         "--execute", "generate-sql.ipynb",
         "--output", "executed.ipynb"],
        cwd=ROOT,
        check=True,
    )

HELP = f"""\
usage: {argv[0]} <command>\n
<command>:
    seed: generate a seed
    help: shows this help
"""

def help():
    raise Exception(HELP)

FUNC_HANDLER = {
    "seed": { "func": seed, "desc": "generate seed for the project",},
    "help": { "func": help, "desc": "shows help",},
    "sql":  { "func": sql,  "desc": "generate sql inserts"}
}


def main():
    try:
        if len(argv) < 2:
            help()
        c = FUNC_HANDLER.get(argv[1])
        if c == None:
            help()
        print(c.get("desc"))
        (c.get("func") or help)()
        exit(0)
    except Exception as e:
        print(e)
        exit(1)



if __name__ == "__main__":
    main()
