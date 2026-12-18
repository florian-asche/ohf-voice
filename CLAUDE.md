# Rules for Claude

Documentation repository, see [behavior.md](behavior.md). Everything on GitHub is written in English.

## Branches
- `main`: current state only. `proposals`: target state (everything that does not exist yet). `design/future-architecture`: overall design.
- Changes reach each of them by pull request. When `main` changes, merge it into `proposals`.
- A new or removed epic is also updated in the table of the README on `main`.

## Improvement topics
- Every topic is its own file: `docs/improvements/<epic>/<topic>.md` (state, today, wanted, details).
- The overview of topics is in the README on `proposals`. `main` shows no topics and nothing about what is wanted beyond the epic table.

## Ideas
- When Claude has an idea (an improvement, a design proposal), it is recorded as a GitHub issue in this repository (`florian-asche/ohf-voice`), not only mentioned in chat.
- It is also listed in [docs/improvements/suggestions.md](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md) with the issue link and "Claude" as the source of the idea.

## Issues and documentation
- Every issue that is opened, in this repository or elsewhere (for example `OHF-Voice/backlog-issues`), gets a link to its documentation page here (today and proposal), under a "Links" section of the issue.
- Link the `proposals` URL of the section, and only once the page is pushed there. The page links the issue in return.

## Planning
- Improvements are ordered as epic → issue → sub-issue. Start with the top-level (epic) view in [docs/improvements/README.md](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/README.md); break an epic down only when asked.
