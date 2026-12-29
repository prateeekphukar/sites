#!/usr/bin/env python3
"""Read visible regular files in one explicit POSIX folder; output a sorted SHA-256 manifest."""
import argparse
import hashlib
import json
import os
import stat
import sys

MAX_ENTRIES = 10000
MAX_BYTES = 100 * 2**20


def safe_dir_flags():
    if not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY") or os.open not in os.supports_dir_fd:
        raise ValueError("POSIX descriptor-relative no-follow access required")
    return os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def open_root(path):
    flags = safe_dir_flags()
    path = os.path.abspath(path)
    fd = os.open("/", flags)
    try:
        for component in path.split("/")[1:]:
            if component:
                child = os.open(component, flags, dir_fd=fd)
                os.close(fd)
                fd = child
        return fd
    except BaseException:
        os.close(fd)
        raise


def identity(st):
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def manifest(root, max_entries=MAX_ENTRIES, max_bytes=MAX_BYTES):
    root_fd = open_root(root)
    results = []
    visited, skipped, total = 0, 0, 0
    root_dev = os.fstat(root_fd).st_dev
    flags = safe_dir_flags()

    def visit(fd, prefix, depth):
        nonlocal visited, skipped, total
        if depth > 64:
            raise ValueError("directory nesting limit")
        initial = os.fstat(fd)
        for name in sorted(os.listdir(fd)):
            visited += 1
            if visited > max_entries:
                raise ValueError("entry limit exceeded")
            if name.startswith("."):
                skipped += 1
                continue
            before = os.stat(name, dir_fd=fd, follow_symlinks=False)
            rel = prefix + name
            if before.st_dev != root_dev or stat.S_ISLNK(before.st_mode):
                skipped += 1
                continue
            if stat.S_ISDIR(before.st_mode):
                sub = os.open(name, flags, dir_fd=fd)
                try:
                    opened = os.fstat(sub)
                    if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
                        raise ValueError("directory changed during scan")
                    visit(sub, rel + "/", depth+1)
                finally:
                    os.close(sub)
            elif stat.S_ISREG(before.st_mode):
                # NONBLOCK prevents hanging on a file that is swapped for a FIFO.
                filefd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
                try:
                    opened = os.fstat(filefd)
                    if not stat.S_ISREG(opened.st_mode) or identity(opened) != identity(before):
                        raise ValueError("file changed during scan")
                    if opened.st_size + total > max_bytes:
                        raise ValueError("byte limit exceeded")
                    digest, size = hashlib.sha256(), 0
                    while True:
                        data = os.read(filefd, 65536)
                        if not data:
                            break
                        size += len(data)
                        if total + size > max_bytes:
                            raise ValueError("byte limit exceeded")
                        digest.update(data)
                    if size != opened.st_size or identity(os.fstat(filefd)) != identity(opened):
                        raise ValueError("file changed during scan")
                    if identity(os.stat(name, dir_fd=fd, follow_symlinks=False)) != identity(opened):
                        raise ValueError("file path changed during scan")
                    total += size
                    results.append({"path": rel, "bytes": size, "sha256": digest.hexdigest()})
                finally:
                    os.close(filefd)
            else:
                skipped += 1
        if identity(os.fstat(fd)) != identity(initial):
            raise ValueError("directory changed during scan")

    try:
        visit(root_fd, "", 0)
    finally:
        os.close(root_fd)
    return {"files": sorted(results, key=lambda x: x["path"]), "total_bytes": total, "skipped_entries": skipped}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", help="specific stable folder, not a symlink")
    args = p.parse_args()
    try:
        print(json.dumps(manifest(args.folder), indent=2))
    except (OSError, ValueError):
        print("Manifest unavailable: use a stable supported folder within scan limits.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
