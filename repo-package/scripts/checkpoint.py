#!/usr/bin/env python3
"""Checkpoint de frente: grava estado retomável e valida campos obrigatórios.

Uso:
  checkpoint.py write <arquivo.json> <frente> <objetivo> <prova> <estado> <proxima_acao> <gatilho>
  checkpoint.py check <arquivo.json>   # sai 1 se faltar campo ou avanço velho (>120 min)
"""
import json
import sys
import time

REQUIRED = ["frente", "objetivo", "prova", "estado", "proxima_acao", "gatilho", "ultimo_avanco"]


def write(path, frente, objetivo, prova, estado, proxima, gatilho):
    data = {
        "frente": frente, "objetivo": objetivo, "prova": prova,
        "estado": estado, "proxima_acao": proxima, "gatilho": gatilho,
        "ultimo_avanco": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "ultimo_avanco_epoch": time.time(),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"OK checkpoint gravado: {path}")
    return 0


def check(path, max_age_min=120):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        print(f"FALHA: checkpoint ilegível: {e}")
        return 1
    missing = [k for k in REQUIRED if not str(data.get(k, "")).strip()]
    if missing:
        print(f"FALHA: campos vazios: {', '.join(missing)}")
        return 1
    age_min = (time.time() - float(data.get("ultimo_avanco_epoch", 0))) / 60
    if age_min > max_age_min:
        print(f"PARADO: último avanço há {age_min:.0f} min (limite {max_age_min}). Próxima ação: {data['proxima_acao']} | Gatilho: {data['gatilho']}")
        return 1
    print(f"OK: {data['frente']} | avanço há {age_min:.1f} min | próxima: {data['proxima_acao']}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 9 and sys.argv[1] == "write":
        sys.exit(write(*sys.argv[2:]))
    if len(sys.argv) == 3 and sys.argv[1] == "check":
        sys.exit(check(sys.argv[2]))
    print(__doc__)
    sys.exit(2)
