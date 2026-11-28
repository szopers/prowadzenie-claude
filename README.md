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
