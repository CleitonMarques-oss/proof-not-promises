#!/usr/bin/env python3
"""Prova rápida de entrega: arquivo existe, tamanho, hash e idade.

Uso: prova.py <arquivo> [arquivo...]
Sai 1 se algum não existir ou estiver vazio.
"""
import hashlib
import os
import sys
import time


def prove(path):
    if not os.path.isfile(path):
        print(f"FALHA: não existe: {path}")
        return False
    size = os.path.getsize(path)
    if size == 0:
        print(f"FALHA: vazio: {path}")
        return False
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    age_min = (time.time() - os.path.getmtime(path)) / 60
    print(f"OK: {path} | {size} bytes | sha256 {h.hexdigest()[:12]} | modificado há {age_min:.1f} min")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(0 if all(prove(p) for p in sys.argv[1:]) else 1)
