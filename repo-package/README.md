# Proof, not promises

A small, dependency-light verification harness for people who use AI coding
agents on research software and need "done" to mean something checkable.

AI agents routinely report completion without evidence. In long autonomous
runs the failures are silent and specific: work stops at a rate-limit reset
and never resumes; state goes stale while status reports keep saying
"running"; self-scores inflate because the author grades its own work; a fix
is declared before anyone opens the result.

This toolkit was built after a real overnight agent run produced no new
artifact after 00:12, a model reset at 01:40 was never resumed, and the stall
was only found when the human asked the next morning. That incident, and nine
others like it, became a regression battery (`evals/`).

## The rules

1. **Named proof before "done".** Completion requires a proof declared in
   advance, on a ladder: deterministic test → independent judge against
   criteria written before the work → real-use check (open the app, run the
   pipeline, read the public page). No named proof, no "done".
2. **Checkpoint at semantic boundaries.** After each real step, persist state,
   next action, resume trigger and proof in a durable file, so a resumed run
   reads the checkpoint, not a lossy conversation summary.
3. **Progress watchdog.** "Alive" is not "progressing": watch observable
   progress (new artifacts, readbacks, test results) and declare a stall when
   none appears by an agreed deadline.
4. **Failure-case regression battery.** Real, anonymized failure incidents
   packaged as pass/fail checks any agent setup can run against itself,
   repeatedly (pass^k, not pass@1).
5. **Plateau circuit-breaker.** After N iterations without measurable gain,
   stop and hand off with options instead of burning budget in a loop.

## Tools (Python 3, standard library only)

- `scripts/watchdog.py <folder> <minutes>` — flags a work front with no new
  file in the window.
- `scripts/checkpoint.py write|check` — writes/validates a resumable state
  file with required fields and progress age.
- `scripts/prova.py <file...>` — existence, size, hash and age of a delivery
  ("prova" = proof in Portuguese).
- `scripts/auditoria.py <checkpoint> <folder> <minutes> [deliveries]` —
  checkpoint + watchdog + proof; passes only if all pass.
- `scripts/plateau.py <state.json> <score>` — plateau circuit-breaker; stops
  after 3 iterations without gain and asks for a HANDOFF.

Templates: `templates/checkpoint.md`, `templates/postmortem.md`,
`templates/handoff.md`.

Evaluation batteries: `evals/casos-reais.md` (10 real failure cases) and
`evals/bateria-capacidade.md` (20 pass/fail capability checks).

## Honest numbers

In judged evaluation cycles in December 2026, independent AI model reviewers
(four different models — not human peer review) scored this work, and the
negative numbers were recorded too: a routing method scored 148/320 against a
149/320 baseline (no measurable gain), and a later cross-fit (119 vs 124)
exposed earlier inflation from training on the test set. Catching that
inflation is the point of the method.

## License

MIT for code. Documentation and evaluation batteries: CC BY 4.0.
