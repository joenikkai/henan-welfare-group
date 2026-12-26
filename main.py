from seed import seed
from sys import argv


HELP = f"""\
usage: {argv[0]} <command>\n
<command>:
    seed: generate a seed
    help: shows this help
"""

def help():
    raise Exception(HELP)

FUNC_HANDLER = {
    "seed":{"func": seed, "desc": "generate seed for the project",},
    "help":{"func": help, "desc": "shows help",},
}


def main():
    try:
        if len(argv) < 2:
            raise Exception(HELP)
        c = FUNC_HANDLER.get(argv[1])
        if c == None:
            raise Exception(HELP)
        print(c.get("desc"))
        (c.get("func") or help)()
    except Exception as e:
        print(e)



if __name__ == "__main__":
    main()
