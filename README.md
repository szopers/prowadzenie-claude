# prowadzenie — a project-steering skill for Claude Code

A skill (shipped as a Claude Code plugin) that turns separate sessions into continuous, independently checked work on a project. *Prowadzenie* is Polish for "running" or "steering" a project.

> **Language note:** the skill's instructions, the agents and the files it creates in your project are written in **Polish**. Claude works with them fine in any language, but expect Polish file names and section headings.

## How it works

- **Acceptance criteria before work.** Every task gets a file with a goal and checkable acceptance criteria, written before any work starts.
- **Executor and independent checker.** The lead session does not do the task itself: it delegates it to the `wykonawca` (executor) agent, and the result is judged by the `sprawdzajacy` (checker) agent in a separate context — it sees only the task file and the change, never the author's reasoning. The checker records the verdict, not the author.
- **Stop gate.** A Stop hook blocks ending the work when watched files changed beyond a threshold and there is no verdict for exactly that state.
- **Autonomy where it can be undone.** Reversible steps the agent takes on its own and logs; irreversible ones (releases, spending, sending anything outside the repo, deleting data) wait for the owner.
- **Data tasks.** A task that fetches or processes data must have completeness criteria: a record count compared with a number independent of both the program and the service that serves the data, coverage, an accounting of dropped records, and a sample checked against the source.
- **State that outlives the session.** A `prowadzenie/` folder in your repository holds the state, a log, tasks, session notes, a scratchpad and long-term memory, tidied up by a separate review pass.
- **Costs, searching for non-obvious solutions, and a rules review when a new model ships** — see `skills/prowadzenie/references/`.

## What you get — at a glance

1. **You give a goal, and the work runs to the end without you.** The session writes the criteria, hands the work to an executor that fixes code rather than tests, and an independent checker verifies every criterion itself. You get a short report.
2. **Contradictory requirements stop the work.** The executor does not guess what you meant or bend a test; it points out the contradiction, the task waits for your decision, and the session takes the next one.
3. **"Tests pass" is not "done".** After a larger code change the session cannot end without a verdict from the independent checker.
4. **Incomplete data shows up at review, not at your client's.** When a service serves only part of a register and its own counter agrees, the rule demands a count from an independent source, so the gap is caught.
5. **A crashed session loses nothing.** The next session recognises the executor's interrupted work and moves it to a named `git stash`, leaving your own uncommitted changes alone.
6. **When the work gets stuck, it looks for another approach.** Several helpers propose solutions independently, each gets the cheapest test that could disprove it, and a critic weeds out the weak ones; it picks a direction on its own only if it can be undone.
7. **After a new model ships, on request, it reviews its own rules** and removes the ones that are no longer needed — one at a time and only with your consent.

## Examples

**You give a goal; the work runs to the end without you.** You say: *"Add a price-per-square-metre function for the reports."* The lead session writes `prowadzenie/zadania/cena-za-metr.md` with checkable criteria (`cena_za_metr(100000, 30)` returns `3333.33`, a metre value of 0 or less raises an error, the existing tests stay untouched) and hands the work to the executor. When the executor's first run fails because an error message starts with a capital letter, it fixes the code — not the test, not the criterion. The checker then runs the function itself for every criterion before passing it. You get a short report: what was done, what the checker found, what could not be checked.

**Contradictory requirements stop the work instead of being papered over.** A task says that the same discount must return 900 in one criterion and 850 in another. The executor does not guess which one you meant and does not bend a test to make it green: it stops, quotes both criteria and creates nothing. The task is put on hold with a recommendation, and the session moves on to the next one.

**"Tests pass" is not "done".** You change 30 lines in `src/` and try to end the session. The Stop hook blocks it: watched files changed beyond the threshold and there is no checker verdict for this exact state. The session has to hand the change to the independent checker first.

**Incomplete data is caught by the criteria, not by your client.** A task downloads records from a map service that silently serves only the records that have a location on the map — only part of the register. The service's own counter matches the download, so a naive check would pass. The data rule requires a count from an independent source (the publisher's statistics, another file, another service), so the gap shows up at review time.

**A crashed session loses nothing.** The session crashes while the executor is halfway through. The next session finds the `zlecone wykonawcy` (delegated) marker without a result and — once it is older than two hours, or right away after you confirm no other session is running — treats the work as interrupted and moves exactly the executor's changes into a named `git stash` — your own uncommitted changes in other files are recorded with fingerprints and left alone. Nothing is committed unchecked, and nothing is deleted.

**When it gets stuck, it looks for a different approach.** If the same review finding comes back after two fixes, the skill runs a short search once per task: several helpers propose alternatives independently, each idea gets the cheapest test that could disprove it, and a separate critic weeds out the weak ones. It picks a direction on its own only if the direction is reversible and keeps the original criteria; otherwise you choose.

**A new model ships — it checks which of its own rules are now dead weight.** Ask for a rules review ("przegląd reguł") and the skill goes through its own rules, asking of each what model weakness it assumes. It proposes removing one rule at a time, only with your consent, and the change is measured like any other.

## Installation

In Claude Code:

```
/plugin marketplace add szopers/prowadzenie-claude
/plugin install prowadzenie@szopers
```

The second command opens the plugin in the `/plugin` panel, where you confirm the installation. From a terminal, without the panel: `claude plugin marketplace add szopers/prowadzenie-claude`, then `claude plugin install prowadzenie@szopers`.

Then, in a project repository, say "załóż prowadzenie" ("set up prowadzenie") — the skill creates the `prowadzenie/` folder and explains what it did.

Requirements: `git`, and Python 3 available as `python` (the session-start and Stop hooks call it by that name). Tested on Windows with Git Bash.

## Contents

```
.claude-plugin/marketplace.json
plugins/prowadzenie/
  .claude-plugin/plugin.json
  agents/sprawdzajacy.md       independent checker
  agents/wykonawca.md          executor of a single task
  hooks/hooks.json             session-start and Stop hooks
  skills/prowadzenie/
    SKILL.md
    references/                delegation brief, costs, solution search, rules review, executor git procedure
    scripts/                   bramka.py (gate), stan.py (status), miara.py (metric)
```

## License

MIT — see [LICENSE](LICENSE).
