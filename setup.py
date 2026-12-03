"""Print or install the PR Review Lite workflow into a local Git checkout."""
import argparse
from pathlib import Path
import subprocess
import sys

KIT = Path(__file__).resolve().parent / "kit"
FILES = {
    ".github/pr-review-lite/review.py": "review.py",
    ".github/workflows/pr-review-lite.yml": "pr-review-lite.yml",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="preview (default)")
    mode.add_argument("--apply", action="store_true", help="write only the listed files")
    args = parser.parse_args()
    root = args.target.resolve()
    checked = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--show-toplevel"],
        check=False, capture_output=True, text=True,
    )
    if checked.returncode or Path(checked.stdout.strip()).resolve() != root:
        parser.error("Target must be the root of a local Git checkout.")
    pending = {}
    for relative, source in FILES.items():
        dest = root / relative
        content = (KIT / source).read_bytes()
        if dest.resolve() != dest or dest.is_symlink():
            parser.error(f"Refusing symlink in destination: {relative}")
        if any(parent.exists() and not parent.is_dir() for parent in (dest.parent, dest.parent.parent)):
            parser.error(f"Expected a directory for {relative}")
        if dest.exists() and (not dest.is_file() or dest.read_bytes() != content):
            parser.error(f"Destination already differs: {relative}")
        if not dest.exists():
            pending[dest] = content
        print(f"{'WRITE' if dest in pending else 'KEEP'} {relative}")
    if args.apply:
        created = []
        try:
            for dest, content in pending.items():
                dest.parent.mkdir(parents=True, exist_ok=True)
                with dest.open("xb") as file:
                    created.append(dest)
                    file.write(content)
        except OSError:
            for dest in created:
                dest.unlink(missing_ok=True)
            sys.exit("Setup could not write the files.")
    print("Mode:", "apply" if args.apply else "dry-run")
    print("Optional Actions secret: PR_REVIEW_OPENAI_API_KEY")
    print("Optional Actions variables: PR_REVIEW_MODEL, PR_REVIEW_LANGUAGE")


if __name__ == "__main__":
    main()
