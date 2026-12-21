"""Verify that a git release tag matches the version in pyproject.toml."""

import sys
import tomllib
from pathlib import Path


def check_release_version(tag: str, pyproject_path: Path | None = None) -> str:
    """Return the validated version string or raise ValueError on mismatch."""
    path = pyproject_path or Path(__file__).resolve().parents[1] / "pyproject.toml"
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    package_version = str(data["project"]["version"]).strip()
    tag_version = tag.removeprefix("v").strip()
    if tag_version != package_version:
        raise ValueError(
            f"Release tag {tag!r} does not match pyproject.toml version {package_version!r}."
        )
    return package_version


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: check_release_version.py <tag>", file=sys.stderr)
        return 2
    try:
        version = check_release_version(args[0])
    except (OSError, KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Verified release tag {args[0]!r} matches package version {version!r}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
