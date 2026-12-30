#!/usr/bin/env python3
"""Disjuntor de platô (método Ada): para loop sem ganho líquido.

Uso: plateau.py <arquivo-estado.json> <placar-atual> [max-sem-ganho=3]
Registra melhor placar e sequência sem ganho. Sai 2 quando deve parar
(preservar trabalho e escrever HANDOFF), 0 para continuar.
"""
import json
import os
import sys


def main(path, score, max_streak=3):
    state = {"best": None, "zero_streak": 0}
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            state = json.load(f)
    if state["best"] is None or score > state["best"]:
        state = {"best": score, "zero_streak": 0}
        verdict, code = f"AVANÇOU: novo melhor placar {score}", 0
    else:
        state["zero_streak"] += 1
        if state["zero_streak"] >= max_streak:
            verdict, code = (f"PLATÔ: {state['zero_streak']} iterações sem ganho "
                             f"(melhor {state['best']}). PARAR, preservar e escrever HANDOFF."), 2
        else:
            verdict, code = (f"SEM GANHO: placar {score} ≤ melhor {state['best']} "
                             f"({state['zero_streak']}/{max_streak})"), 0
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f)
    print(verdict)
    return code


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], float(sys.argv[2]),
                  int(sys.argv[3]) if len(sys.argv) > 3 else 3))
