import argparse
from oneline import main as oneline_run
from nitch import main as nitch_run
from default import main as default_run
def main():
    parser = argparse.ArgumentParser(prog="fetcher")
    parser.add_argument("--nitch", action="store_true")
    parser.add_argument("--oneline", action="store_true")
    parser.add_argument("--ascii")  # takes a value
    args = parser.parse_args()
    if args.nitch:
        nitch_run()
    elif args.oneline:
        oneline_run()
    else:
        default_run(args.ascii)
