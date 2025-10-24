import argparse
from emoji import emojize
from rich import print


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="prints a happy emoji")
    parser.add_argument("--name", default=":smile", help="show your happy")
    parser.add_argument("--msg", default=": I'm living my best life", help="why are you happy")
    return parser


def render_emoji(name: str, msg: str) -> str:
    """Return the combined emoji + message string."""
    symbol = emojize(
        name, language="alias"
    )  
    output = (
        f"{symbol}{msg}".rstrip()
    )  
    return output


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()


    name = str(args.name) 
    msg = str(args.msg) 

    result = render_emoji(name, msg)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
