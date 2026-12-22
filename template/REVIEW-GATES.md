# Review gates

These gates sit between an author agent and a merge. Their purpose is to keep independence, to cap rework, and to make sure an approval applies only to the work that was actually shown.

## Pipeline

1. **Author agent.** Opens a change from a written brief. Writes a handoff with verifiable done-checks (see `HANDOFF-BRIEF.md`). Does not approve or merge its own change.
2. **Independent reviewer.** A different agent, such as a reviewer bot, reviews the change against the brief and the done-checks. The reviewer may request changes or approve the current head.
3. **Method or fit check.** Confirms the change is the work that was asked for, not a substitute, and that it stays inside the stated scope and limits.
4. **CI guard.** Automated checks must pass on the exact head that will be merged. A pass on an earlier commit does not count.
5. **Bot merge.** Once the independent reviewer’s approval is on the current head and the required checks are green, a bot may merge. The human’s approval is not required for this step. Irreversible or external actions, tags, releases, and the final release stay with the human, and the human can still hold a pull request or request changes.

## Rules that make the gates real

- The author and the reviewer are different agents. Neither reviews nor merges their own work.
- An approval covers exactly the item that was shown. If the branch head, the diff, or the brief changes, the previous approval does not carry forward. Get a fresh review and a fresh approval on the new head.
- Rework is capped at two rounds. After the second failed or incomplete pass, escalate to the human. Do not start a third round of the same change.
- Limits the human set in the brief are copied into the work word for word. They are not paraphrased.
- The human is not asked the same question twice. If a question was already answered, record the answer and move on, or escalate a genuine new issue.

## What the human is for

Agents can prepare, review, approve a pull request, and merge it. The human remains the only approver of:

- Irreversible or external actions (send, post, trade, purchase, delete, share, submit, final release)
- Tags and releases
- Anything the brief marked as human-only

A pull request lands on the independent reviewer’s approval of the current head plus green required checks. A green CI run alone is not sufficient. A repository setting, such as a required code-owner review, can still make the hosting platform ask for a human review on protected workflow files.
