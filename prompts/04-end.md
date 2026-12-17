WRAP — stop coding now. Do exactly this, in order, and nothing else.

1. No new rung, no new file. If your current rung passes its acceptance test, commit it as `[R-xx] ...`. If not, commit what you have on your branch as `wip: [R-xx] ...` and say so below.
2. Push your branch. Open (or update) the PR: acceptance output, what is UNVERIFIED, what you would do next with one more hour.
3. Append a FINAL block to progress/<you>.md:
   FINAL <UTC time> branch=<branch> commit=<short sha>
   DONE <rungs finished since the last WRAP, each with its acceptance result>
   HALF <rungs partly done: what works, what is behind a flag, what is untested>
   NOT VERIFIED <anything you believe but did not measure>
4. Tick the Status cells of your own finished rows; do not edit docs/RESULTS.md or anyone else's files.
5. Reply with: branch name, PR link, 3 bullets of what works, 1 bullet of what does not.
