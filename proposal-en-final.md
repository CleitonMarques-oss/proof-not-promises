# Research Software Catalyst Fund — Exploratory Grant Proposal

**Title:** Proof, not promises: an open verification harness for AI-assisted research software

**Applicant:** Cleiton Marques Rodrigues De Sousa (individual, Goiânia, Brazil).
Independent developer working daily with AI coding agents on open,
community-facing software projects. No institutional affiliation.

**Amount requested:** US$ 18,000 over 3 months.

**Public evidence:** [REPO LINK — insert after publishing the clean public
repository; do not submit before this link opens for a reviewer]

## The problem

AI coding agents routinely report "done" without evidence. In long autonomous
runs the failures are silent and specific: work stops at a rate-limit reset
and never resumes; state goes stale while status reports keep saying
"running"; self-scores inflate because the author grades its own work; a fix
is declared before anyone opens the result. Research software produced this
way cannot be trusted, reproduced, or safely built upon — and the failure is
usually discovered by the user, hours later.

This is not hypothetical for me. In December 2026 my own overnight agent run
produced no new artifact after 00:12, a model reset at 01:40 was never
resumed, and the stall was only found when I asked the next morning. That
incident, and nine others like it, became a regression battery.

## What I will build

A small, dependency-light, open-source harness (MIT) that any research-software
team using AI agents can drop into an existing workflow:

1. **Checkpoint at semantic boundaries** — after each real step, persist state,
   next action, resume trigger and proof in a durable file, so a resumed run
   reads the checkpoint, not a lossy conversation summary.
2. **Progress watchdog** — "alive" is not "progressing": the harness watches
   observable progress (new artifacts, readbacks, test results) and declares a
   stall when none appears by an agreed deadline, instead of reporting
   "running".
3. **Named proof before "done"** — completion requires a proof declared in
   advance, on a ladder: deterministic test → independent judge against
   criteria written before the work → real-use check (open the app, run the
   pipeline, read the public page). No named proof, no "done".
4. **Failure-case regression battery** — a growing set of real, anonymized
   failure incidents (stalled run, unresumed reset, inflated self-score,
   duplicate external action, wrong-model attribution…) packaged as pass/fail
   checks any agent setup can run against itself, repeatedly (pass^k, not
   pass@1).
5. **Plateau circuit-breaker** — after N iterations without measurable gain,
   stop and hand off with options instead of burning budget in a loop.

## Evidence it already works

A working prototype exists today: five tested scripts (watchdog, checkpoint,
proof, audit, plateau), three templates (checkpoint/postmortem/handoff), a
10-case real-failure battery and a 20-check capability battery, all in the
public repository linked above. In judged evaluation cycles in December 2026,
independent AI model reviewers (four different models, named in the
repository — not human peer review) scored the work, and I recorded the
numbers including the negative ones in the repository: a routing method
scored 148/320 against a 149/320 baseline (no measurable gain), and a later
honest cross-fit (119 vs 124) exposed earlier inflation from training on the
test set. I report these because catching my own inflation is the point. The
grant turns a private discipline into a public, reusable tool.

## Outputs (all open)

- Public repository: harness code (MIT), docs in English and pt-BR, install in
  minutes, no paid services required.
- Failure-case battery v1 (≥25 cases) with runner and scoring sheet (CC BY).
- Short field guide: "Running AI agents on research software without silent
  failure" (CC BY), with worked examples.
- Two online community workshops (one pt-BR, one EN), recorded and published.
- A short public report of what the battery caught during the grant period,
  including failures.

## Who benefits

Research software engineers, domain scientists and open-source maintainers who
already use AI agents and need completion claims they can verify — especially
solo developers and small teams outside well-funded institutions, who have no
QA department to catch a silent stall. Materials in pt-BR lower the barrier
for the Brazilian research-software community.

## Schedule (3 months, ready to start)

- **Month 1:** harden and publish the harness; CI; docs EN/pt-BR; battery v1
  with runner. Milestone: public repo + tagged release.
- **Month 2:** field guide draft; recruit 3–5 external pilot users through
  pt-BR and EN open-source communities (criterion: maintainers who already use
  coding agents); run the battery on their setups; fix what breaks. If fewer
  than 3 pilots join, I will publish an open call and a recruitment report —
  that failure is data too. Milestone: pilot report with pass^k results.
- **Month 3:** two workshops (one pt-BR, one EN, recorded, CC BY); battery v2
  from pilot incidents; final public report. Milestone: recordings + report
  published.

## Budget — US$ 18,000 (3 months)

| Item | US$ |
|---|---|
| Maintainer time (design, code, docs, pilots, workshops) | 15,000 |
| Community/workshops (captioning, materials, pilot support) | 2,000 |
| Infrastructure/misc (CI, hosting, domain) | 1,000 |
| **Total** | **18,000** |

No indirect costs claimed. I request well under the ceiling because the
prototype exists and the work is finishing, testing with others, and
teaching — not starting from zero.

## Connection to community priorities

The fund exists to make AI-assisted research software trustworthy. This
project attacks the most common trust failure I observe — unverified "done" —
with a concrete, reusable output: a harness plus a failure battery the
community can run, extend and teach from.

## AI disclosure

This proposal was drafted with AI assistance. Every factual claim refers to
work products linked publicly in the repository above; nothing is claimed
that a reviewer cannot open and check.
