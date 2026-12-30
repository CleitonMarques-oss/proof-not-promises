#!/usr/bin/env python3
"""Watchdog de progresso: acusa frente parada por falta de arquivo novo.

Uso: watchdog.py <pasta-ou-arquivo> <minutos-max-sem-avanco>
Sai 0 se houve avanço dentro do prazo; 1 se parado; 2 em erro de uso.
Imprime o arquivo mais recente e há quanto tempo mudou.
"""
import os
import sys
import time


def newest(path, fresh_after=0.0):
    best, best_mtime = None, 0.0
    if os.path.isfile(path):
        return path, os.path.getmtime(path)
    for root, _dirs, files in os.walk(path):
        for name in files:
            p = os.path.join(root, name)
            try:
                m = os.path.getmtime(p)
            except OSError:
                continue
            if m > best_mtime:
                best, best_mtime = p, m
                if best_mtime >= fresh_after:
                    return best, best_mtime
    return best, best_mtime


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    path, limit_min = sys.argv[1], float(sys.argv[2])
    if not os.path.exists(path):
        print(f"PARADO: caminho não existe: {path}")
        return 1
    best, mtime = newest(path, fresh_after=time.time() - limit_min * 60)
    if best is None:
        print(f"PARADO: nenhum arquivo em {path}")
        return 1
    age_min = (time.time() - mtime) / 60.0
    stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(mtime))
    if age_min <= limit_min:
        print(f"AVANÇANDO: avanço recente {stamp} ({age_min:.1f} min atrás): {best}")
        return 0
    print(f"PARADO: último avanço {stamp} ({age_min:.1f} min atrás, limite {limit_min:.0f}): {best}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
