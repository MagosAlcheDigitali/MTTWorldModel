# BLACK BOX — learning the invisible world through interaction

Hackbridge × neXus AI Hackathon 2027 · **World Model** track · 3 people · one repo.
Repo: <https://github.com/RioluMeltan/MTTWorldModel>

A hidden-physics board is built by the judges and sealed. The AI never sees inside: it only
launches a ball from an entry slot and reads three noisy numbers. From a small budget of probes
it works out which worlds could be inside, keeps several when they cannot be told apart,
predicts probes it has never run, and notices when the inside changes. Then the box opens and
the truth is put next to the inference.

| | |
|---|---|
| Track | World Model |
| Semi-final | 22–24 Jan 2027, Xidian University Guangzhou Institute (in person, 3 days) |
| Submission-ready target | Sat 10 Jan 2027 — **assumption**, confirm in `docs/08-OPEN-QUESTIONS.md` |
| Team seats | integrator (you + DeepSeek) · `codex-a` inference · `codex-b` physics |

## Where things are

| Path | The question it answers |
|---|---|
| `docs/00-BRIEF.md` | what we are building, the four claims, what we are *not* doing |
| `docs/01-PRINCIPLES.md` | the 8 rules every change is checked against (lower number wins) |
| `docs/02-CONTRACTS.md` | who owns which file, and the frozen seam between the three agents |
| `docs/03-LADDER.md` | **the work queue** — rungs R-00…, ship lines S1–S3 |
| `docs/04-ARCHITECTURE.md` | data flow, invariants, what was rejected and why |
| `docs/05-EVALUATION.md` | metric definitions, baselines, protocol, kill criteria |
| `docs/06-DEMO-90S.md` | the 90-second demo script and which rung enables each beat |
| `docs/07-WORKFLOW.md` | branches, claims, sync cadence, merge/conflict rules, why the stack is split this way |
| `docs/08-OPEN-QUESTIONS.md` | every decision still pending, with the default we built on |
| `docs/09-WRAP-UP.md` | the end protocol (freeze → merge → eval → tag → submission) |
| `docs/RESULTS.md` | generated numbers — the only place a slide number may come from |
| `docs/adr/` | decisions that changed a contract or the direction |
| `prompts/` | what to paste to each Codex teammate: start, sync, end |
| `.agents/skills/` | repo skills (Codex loads them automatically): rung, sync, eval-gate, domain, demo |
| `progress/` | append-only per-agent logs — the claim ledger |
| `knowledge/` | sources and glossary |
| `bbx/` | the package; `bbx/contracts.py` is the seam |

## Run it

```bash
uv sync
uv run pytest          # 19 boot tests
uv run bbx verify      # contracts OK + which modules are still stubs
uv run bbx demo --scenario mini --budget 6     # R-06, not yet
uv run bbx eval --n-worlds 50 --budget 8       # R-07, not yet
```

**Status: boot only (R-00 landed 17 Dec 2026).** Nothing past boot has been built. The next rungs
are R-01 (codex-b) and R-03 (codex-a). See `docs/03-LADDER.md`.
