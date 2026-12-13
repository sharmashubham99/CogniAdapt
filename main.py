"""CogniAdapt entry point.  Usage: python main.py [--home DIR]"""
import argparse
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description="CogniAdapt: cognitive-load-aware adaptive interface")
    ap.add_argument("--home", help="data directory (default: ~/.cogniadapt or $COGNIADAPT_HOME). "
                                   "Use a separate directory per participant in a study.")
    args = ap.parse_args()

    from cogniadapt.app import App
    app = App(home=args.home)
    if getattr(app, "declined", False):
        print("Consent not given. Exiting.")
        return 1
    app.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
