# 08 · Open questions (defaults we built on)

A doubt goes here, not into a redesign. Status: **assumed** = the repo is built on the default in
column 2; change the answer and the integrator propagates it before anyone builds on it.

| # | Question | Default assumed | Owner | By when | Status |
|---|---|---|---|---|---|
| Q1 | When is the **online qualifier** submission due (code + write-up/video before the 22–24 Jan semi-final)? The site publishes only the semi-final date. | submission-ready **Sat 10 Jan 2027**, then freeze; semi-final 22–24 Jan | you | this week — check the organiser portal/WeChat group | assumed |
| Q2 | Hidden-world domain: 2D hidden-physics board vs water network (WNTR) vs resistor network | **2D hidden-physics board** (`Board` 12×8, 4×3 slots, peg/wall/friction, 27 probes) — ADR-0001 | you | before the start prompts go out | assumed |
| Q3 | GitHub repo | `https://github.com/RioluMeltan/MTTWorldModel` (exists, `main` empty apart from README) | — | done | settled |
| Q4 | The two Codex teammates: domains + hardware | **codex-a = inference/ML, codex-b = physics/simulation**; laptops, CPU only | you | before the start prompts go out | assumed |
| Q5 | Track registration | **World Model** | you | confirm you registered under that track | assumed |
| Q6 | Team size: add a 4th teammate (3–5 allowed)? | **no** — 3 seats are fully allocated; a 4th needs a new ownership column first | you | 5 Jan | assumed |
| Q7 | Product name in the write-up / UI | **BLACK BOX** (working title; repo is MTTWorldModel) | you | 10 Jan | open |
| Q8 | Repo visibility + licence | **private** until submission, MIT added at wrap-up | you | 10 Jan | open |
| Q9 | Physical hardware box (R-22, HKD 260–710) | **no** before the semi-final; decide during the in-person days if S3 is met | you + codex-b | 5 Jan | open |
| Q10 | Enlarging the probe space (more angles/speeds) or adding a sensor channel | **frozen at 27 probes / 3 channels** — it defines identifiability (C3); change is an ADR + re-run eval | integrator | — | frozen |
| Q11 | Does the qualifier accept a video only, or a repo link? | assume **both**; the wrap-up produces both | you | when Q1 is known | assumed |

**Resolved by the boot scaffold (17 Dec 2026):** repo created and scaffolded; `.agents/skills/`
used for repo skills (Codex loads them automatically from the repo root); package name `bbx`;
`uv` for the environment; ADR-0001/0002/0003 written.
