#!/usr/bin/env python3
"""Download, SHA-256 verify, and extract the official Apache SpamAssassin public corpus.

Cached under untracked datasets/spamassassin/ so repeat runs are instant and offline.
Zero third-party Python dependencies.
"""
import argparse
import hashlib
import os
import sys
import tarfile
import tempfile
import urllib.request

BASE_URL = "https://spamassassin.apache.org/old/publiccorpus"

# Pinned official Apache SpamAssassin public corpus tarballs (SHA-256 verified).
CORPORA = {
    "easy_ham": {
        "filename": "20030228_easy_ham.tar.bz2",
        "url": f"{BASE_URL}/20030228_easy_ham.tar.bz2",
        "sha256": "2b7b65904bcfcc31d2b5f51946f2d261370b257402cbbd62930b46ab83367438",
        "extracted_subdir": "easy_ham",
    },
    "hard_ham": {
        "filename": "20030228_hard_ham.tar.bz2",
        "url": f"{BASE_URL}/20030228_hard_ham.tar.bz2",
        "sha256": "ce2ce67880643dbde65ea7f85bffbfe4417349c4bd80b6b0de56262ae6b0a9c9",
        "extracted_subdir": "hard_ham",
    },
    "spam": {
        "filename": "20030228_spam.tar.bz2",
        "url": f"{BASE_URL}/20030228_spam.tar.bz2",
        "sha256": "c08debc32413804949a866be45ef78195cec2cbafd1da744ed76cdb860589743",
        "extracted_subdir": "spam",
    },
}


def repo_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def default_corpus_dir() -> str:
    return os.path.join(repo_root(), "datasets", "spamassassin")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def safe_extract_tar(tar_path: str, dest_dir: str) -> int:
    os.makedirs(dest_dir, exist_ok=True)
    real_dest = os.path.realpath(dest_dir)
    extracted = 0
    with tarfile.open(tar_path, "r:bz2") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            # Reject absolute paths or traversal components.
            norm = os.path.normpath(member.name)
            if norm.startswith("..") or os.path.isabs(norm):
                raise RuntimeError(f"Refusing unsafe tar member path: {member.name!r}")
            target = os.path.realpath(os.path.join(real_dest, norm))
            if not (target == real_dest or target.startswith(real_dest + os.sep)):
                raise RuntimeError(f"Refusing tar path escape: {member.name!r}")
            os.makedirs(os.path.dirname(target), exist_ok=True)
            src = tf.extractfile(member)
            if src is None:
                continue
            with src, open(target, "wb") as out:
                while True:
                    buf = src.read(1 << 16)
                    if not buf:
                        break
                    out.write(buf)
            extracted += 1
    return extracted


def download_file(url: str, dest: str) -> None:
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix=".download-", dir=os.path.dirname(dest))
    os.close(fd)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "graphein-html-torture/1.0"})
        with urllib.request.urlopen(req, timeout=60) as resp, open(tmp_path, "wb") as out:
            while True:
                buf = resp.read(1 << 16)
                if not buf:
                    break
                out.write(buf)
        os.replace(tmp_path, dest)
    except Exception:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def ensure_corpus(
    corpus_dir: str,
    names=None,
    extract: bool = True,
    verify_only: bool = False,
    quiet: bool = False,
) -> dict:
    """Ensure selected SpamAssassin tarballs exist, match pinned SHA-256, and are extracted."""
    selected = list(names) if names else list(CORPORA.keys())
    extracted_root = os.path.join(corpus_dir, "extracted")
    results = {}

    for name in selected:
        if name not in CORPORA:
            raise ValueError(f"Unknown corpus {name!r}; expected one of {sorted(CORPORA)}")
        spec = CORPORA[name]
        tar_path = os.path.join(corpus_dir, spec["filename"])
        expected = spec["sha256"]

        if os.path.isfile(tar_path):
            actual = sha256_file(tar_path)
            if actual != expected:
                if verify_only:
                    raise RuntimeError(
                        f"SHA-256 mismatch for {tar_path}: expected {expected}, got {actual}"
                    )
                if not quiet:
                    print(
                        f"[fetch_spamassassin] {spec['filename']} hash mismatch; re-downloading...",
                        file=sys.stderr,
                    )
                download_file(spec["url"], tar_path)
                actual = sha256_file(tar_path)
                if actual != expected:
                    raise RuntimeError(
                        f"SHA-256 mismatch after download for {tar_path}: expected {expected}, got {actual}"
                    )
            elif not quiet:
                print(f"[fetch_spamassassin] cached & verified: {spec['filename']} ({expected[:12]}...)", file=sys.stderr)
        else:
            if verify_only:
                raise FileNotFoundError(f"Missing cached tarball: {tar_path}")
            if not quiet:
                print(f"[fetch_spamassassin] downloading {spec['url']} ...", file=sys.stderr)
            download_file(spec["url"], tar_path)
            actual = sha256_file(tar_path)
            if actual != expected:
                os.unlink(tar_path)
                raise RuntimeError(
                    f"SHA-256 mismatch for {spec['filename']}: expected {expected}, got {actual}"
                )
            if not quiet:
                print(f"[fetch_spamassassin] verified SHA-256: {spec['filename']} ({expected[:12]}...)", file=sys.stderr)

        subdir = os.path.join(extracted_root, spec["extracted_subdir"])
        stamp = os.path.join(extracted_root, f".{name}.{expected[:16]}.ok")
        file_count = 0
        if extract and not verify_only:
            if not (os.path.isdir(subdir) and os.path.isfile(stamp)):
                if not quiet:
                    print(f"[fetch_spamassassin] extracting {spec['filename']} -> {extracted_root}", file=sys.stderr)
                file_count = safe_extract_tar(tar_path, extracted_root)
                with open(stamp, "w", encoding="utf-8") as sf:
                    sf.write(f"{expected}\n{file_count}\n")
            else:
                file_count = sum(1 for n in os.listdir(subdir) if os.path.isfile(os.path.join(subdir, n)))

        results[name] = {
            "tarball": tar_path,
            "sha256": expected,
            "extracted_dir": subdir,
            "file_count": file_count,
        }

    return results


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Fetch and SHA-256 verify Apache SpamAssassin public corpus.")
    ap.add_argument("--corpus-dir", "--dest", default=default_corpus_dir(), help="Cache directory (default: datasets/spamassassin)")
    ap.add_argument("--corpora", nargs="+", choices=sorted(CORPORA.keys()), default=list(CORPORA.keys()),
                    help="Which SpamAssassin subsets to fetch (default: all 3)")
    ap.add_argument("--no-extract", action="store_true", help="Only download & verify tarballs without extracting")
    ap.add_argument("--verify-only", action="store_true", help="Fail if tarballs are missing or fail SHA-256 verification")
    ap.add_argument("--quiet", action="store_true", help="Suppress progress messages")
    args = ap.parse_args(argv)

    res = ensure_corpus(
        corpus_dir=args.corpus_dir,
        names=args.corpora,
        extract=not args.no_extract,
        verify_only=args.verify_only,
        quiet=args.quiet,
    )
    if not args.quiet:
        total = sum(v["file_count"] for v in res.values())
        print(f"[fetch_spamassassin] ready in {args.corpus_dir} ({len(res)} tarballs verified, {total} files extracted)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
