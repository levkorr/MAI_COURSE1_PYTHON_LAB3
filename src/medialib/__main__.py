import argparse
import sys
from .errors import CatalogError
from .manager import parse_help, run_session


def parse_session_args():
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        parse_help()
        sys.exit(0)

    parser = argparse.ArgumentParser(prog="medialib", add_help=False)
    parser.add_argument("path", nargs="?")

    return parser.parse_args()


def main():
    args = parse_session_args()
    run_session(args.path)


if __name__ == "__main__":
    try:
        main()
    except CatalogError as e:
        print(f"Expected error: {e}", file=sys.stderr)
    except OSError as e:
        print(f"File error: {e}", file=sys.stderr)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
