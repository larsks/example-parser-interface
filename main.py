import argparse

from coldpress import models
from coldpress.parsers import load_parsers

parsers = load_parsers()


class Args(argparse.Namespace):
    port: int = 8000
    target: str = ""


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--port", "-p", type=int, default=8000)
    p.add_argument("target")

    return p.parse_args(namespace=Args)


def main():
    args = parse_args()

    cfg = models.ParserConfig(
        target_nodeip=args.target,
        port=args.port,
    )

    for k, v in parsers.items():
        print(f"params for parser {k}:")
        print(v.create_params(cfg).model_dump_json(indent=2))


if __name__ == "__main__":
    main()
