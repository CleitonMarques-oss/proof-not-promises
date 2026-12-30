#!/usr/bin/env python3
"""Auditoria anti-perda de uma frente: junta checkpoint + avanço + prova.

Uso: auditoria.py <checkpoint.json> <pasta-da-frente> <min-max-sem-avanco> [entrega...]
Sai 0 só se tudo passar. Qualquer falha é nomeada, nunca escondida.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script), *args],
                       capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    return r.returncode == 0


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    checkpoint, pasta, minutos, entregas = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    ok = True
    ok = run("checkpoint.py", "check", checkpoint) and ok
    ok = run("watchdog.py", pasta, minutos) and ok
    if entregas:
        ok = run("prova.py", *entregas) and ok
    print("AUDITORIA: PASSOU" if ok else "AUDITORIA: FALHOU — corrigir antes de declarar avanço")
    sys.exit(0 if ok else 1)
