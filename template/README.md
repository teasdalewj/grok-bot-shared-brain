# Template

Copy these files into your own workspace and replace the examples.

| File | What it is |
|---|---|
| `INDEX.md` | Small shared index. Cap: 200 lines or 25 KB. |
| `topics/TOPIC-NOTE.md` | Topic-file template, opened only when an index row names it. |
| `BRAIN-RULES.md` | Single writer, notes as pointers, live re-check, archive on supersede, status in topic files, cleanup checklist. |
| `REVIEW-GATES.md` | Author agent, independent reviewer bot, method/fit check, CI guard, bot merge. |
| `HANDOFF-BRIEF.md` | Standard handoff with verifiable done-checks. |
| `measure_tokens.py` | Compare index vs log token counts (tiktoken `cl100k_base`). |
| `requirements.txt` | Python dependency for the script. |

Start with `INDEX.md` and `BRAIN-RULES.md`. Add the review gates once more than one agent is writing changes.
