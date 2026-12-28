"""Shared file boundary for public analytic and anonymous review archives."""

from pathlib import Path, PurePosixPath
from collections.abc import Callable
import re
import subprocess
from urllib.parse import unquote


EXCLUDED_PARTS = {".git", ".idea", "dist", "out", "build", "__pycache__", ".direnv", ".secrets", "credentials.local"}
PRIVATE_NAMES = {".envrc", ".secrets", ".npmrc", ".netrc", ".pypirc", "id_rsa", "id_ed25519", "credentials.local"}
PRIVATE_SUFFIXES = {".pem", ".key", ".p8", ".p12", ".pfx", ".jks", ".keystore", ".mobileprovision"}

# These are reading copies from the already blinded archive. The full archive
# stays available inside the packet for verification of any other evidence.
METHODS_FILES = (
    "docs/external-methods-review-request.md",
    "paper/emergency-review-constitutional-court-design.pdf",
    "paper/technical-supplement.pdf",
    "paper/source-audit.csv",
    "paper/emergency-estimates.csv",
    "REPLICATION.md",
    "docs/emergency-analysis-plan-v1.md",
    "docs/emergency-version-audit.md",
    "docs/emergency-paired-study.md",
    "docs/emergency-literature-search.md",
    "docs/emergency-followup-protocol-v1.md",
    "docs/evidence-acquisition-priorities.md",
    "reports/review-data-quality-v1.md",
)
METHODS_ARCHIVE = "emergency-methods-review-v1.zip"


def write_transformed_utf8(source: Path, destination: Path, transform: Callable[[str], str]) -> None:
    """Apply intentional redactions without normalizing frozen source newlines."""
    text = source.read_bytes().decode("utf-8")
    destination.write_bytes(transform(text).encode("utf-8"))


def check_review_pdf(path: Path, forbidden: list[bytes]) -> None:
    """Check visible text, document properties, XMP and hyperlink targets after decoding."""
    def read(*command: str) -> str:
        return subprocess.run(command, check=True, capture_output=True).stdout.decode("utf-8", "replace")

    text = read("pdftotext", str(path), "-")
    info = read("pdfinfo", str(path))
    urls = read("pdfinfo", "-url", str(path))
    xmp = read("pdfinfo", "-meta", str(path))
    if not text.strip():
        raise SystemExit(f"Empty or unreadable review PDF: {path.name}")
    for author in re.findall(r"^Author:[ \t]*(.*)$", info, re.MULTILINE):
        if author.strip().casefold() not in ("", "anonymous", "technical supplement"):
            raise SystemExit(f"Identifying author property in review PDF: {path.name}")
    decoded = unquote("\n".join((text, info, urls, xmp))).casefold()
    if any(token.decode().casefold() in decoded for token in forbidden):
        raise SystemExit(f"Identifying content in decoded review PDF: {path.name}")
    if re.search(r"\b(?:file|mailto):", urls, re.I):
        raise SystemExit(f"Local or personal link in review PDF: {path.name}")


def excluded_name(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return (
        parts[:2] == ("data", "raw")
        or parts == ("docs", "submission-readiness.md")  # Local correspondence and submission notes.
        or any(part in EXCLUDED_PARTS for part in parts)
        or any(part in PRIVATE_NAMES or part.startswith("credentials.local.") for part in parts)
        or any((part == ".env" or part.startswith(".env.")) and part != ".env.example" for part in parts)
        or PurePosixPath(name).suffix in PRIVATE_SUFFIXES | {".iml", ".pyc", ".class"}
        or PurePosixPath(name).name == ".DS_Store"
    )


def skip_source(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    if excluded_name(relative.as_posix()):
        return True
    # Reject links rather than following a link outside the declared input tree.
    if any(parent.is_symlink() for parent in [path, *path.parents] if parent != root and root in parent.parents):
        raise SystemExit(f"Archive source must not be a symbolic link: {relative}")
    return False


def validate_member_name(name: str) -> None:
    parts = PurePosixPath(name).parts
    if not name or "\\" in name or ":" in name or name.startswith("/") or any(p in {".", "..", ""} for p in name.split("/")):
        raise SystemExit(f"Unsafe archive member name: {name!r}")
    if not parts or excluded_name(name):
        raise SystemExit(f"Excluded archive member: {name}")
