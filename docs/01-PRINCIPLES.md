# 01 · Principles

Eight rules, ordered: **when two collide, the lower number wins.** Each names the failure it
prevents and what breaking it looks like.

1. **One bounded world family.**
   Prevents: an infinite hypothesis space where inference is impossible and the demo cannot be defended.
   Broken when: a judge can draw a world the grammar does not generate; a `WorldSpec` for the hidden
   world is constructed anywhere other than `bbx/family.py` or a test; the builder UI offers anything
   outside the grammar.

2. **The inference path sees observations only.**
   Prevents: leaked ground truth, fake accuracy, a demo that dies on "how does it know?".
   Broken when: a selector or belief signature mentions the hidden world; `/world` returns features;
   the test suite can import the hidden spec into the agent side. `run_episode` touches `hidden` only
   on the judge side; a spy selector test (R-06) enforces it.

3. **Every claim is a row in RESULTS.md produced by a command.**
   Prevents: slide numbers that cannot be defended under questioning; stale claims.
   Broken when: a number appears in a sentence with no command behind it; a table is edited by hand.

4. **A baseline exists before a claim.**
   Prevents: "AI adds value" hand-waving. We claim nothing that no baseline could embarrass.
   Broken when: a rung introduces a metric with no comparison row (random / fixed / map_only).

5. **One rung, one branch, one owner, one acceptance test.**
   Prevents: three agents editing one file and silently overwriting each other; half-done work in `main`.
   Broken when: a PR touches another owner's directory; a rung has no testable acceptance line.

6. **Contract changes go through an ADR and land before anyone builds on them.**
   Prevents: silent divergence between three machines.
   Broken when: a field is added to `bbx/contracts.py` inside a feature branch.

7. **The demo is the product; depth is what makes it defensible.**
   Prevents: a tier-3 feature while the 90-second script is broken.
   Broken when: ship line S2 is unmet and someone opens a tier-3 rung.

8. **Say what is unverified.**
   Prevents: an agent's confident summary being read as evidence.
   Broken when: a report has no "not verified" line; a write-up claim cannot be traced to a rung.
