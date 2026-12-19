# Rules for Claude

Documentation repository, see [behavior.md](behavior.md). Everything on GitHub is written in English.

## Branches
- `main`: current state only. `proposals`: target state (everything that does not exist yet).
- Changes reach each of them by pull request. When `main` changes, merge it into `proposals`.
- `main` shows no epics, topics or goals, only the links to the other branches.

## Branch switch
- Every page that exists on both branches has a switch at the top right. Set it with `python3 scripts/branch-switch.py main` (or `proposals`, according to the branch being changed): after adding a page, and after merging `main` into `proposals`.

## Marking changes
- Every page under `docs/architecture/` and `docs/components/` on `proposals` starts with "What changes here" (or "nothing planned"), and its diagrams color what changes (🟡 in progress, 🔵 filed, 🟣 idea, 🔴 goes away).
- A new or changed topic is also marked on the pages it affects. After merging `main`, keep the colored diagrams and carry over the changes from `main`.
- Every open improvement issue within the scope (see "Scope") belongs to a topic.

## Improvement topics
- Every topic has a diagram: what exists today neutral, new parts colored by state (🟡 in progress, 🔵 filed, 🟣 idea), with the legend above it.
- Every topic is its own file: `docs/improvements/<epic>/<topic>.md` (state, today, wanted, details).
- The overview of topics and issues is in the README on `proposals` ("Where it should go"); a new issue also goes into the folded issue table of its epic. `main` shows no epics, topics or goals.

## Suggestions by florian-asche
- Each of their suggestion pages has three parts: 1. Current state, 2. What changes, 3. Target state, each state with a diagram.
- A new suggestion or issue by florian-asche is also listed in `docs/improvements/florian-asche.md` on `proposals`.

## Ideas
- Whenever the maintainer mentions an idea, a wanted change or a proposal (in chat, or in a comment to be written on an issue), it is also worked into this documentation, above all on `proposals`: topic page, overviews and the affected pages.
- When Claude has an idea (an improvement, a design proposal), it is recorded as a GitHub issue in this repository (`florian-asche/ohf-voice`), not only mentioned in chat.
- It is also listed in [docs/improvements/suggestions.md](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md) with the issue link and "Claude" as the source of the idea.

## Issues and documentation
- Every issue that is opened, in this repository or elsewhere (for example `OHF-Voice/backlog-issues`), gets a link to its documentation page here (today and proposal), under a "Links" section of the issue.
- Wherever the documentation is linked (issue or comment), say that it is the maintainer's private documentation.
- Link the `proposals` URL of the section, and only once the page is pushed there. The page links the issue in return.
- If the issue offers no way to add that section (someone else's issue) and a comment is written there for the maintainer, the comment includes the link to the documentation of the topic.

## Planning
- Improvements are ordered as epic → issue → sub-issue. Start with the top-level (epic) view in ["Where it should go" in the README](https://github.com/florian-asche/ohf-voice/blob/proposals/README.md#-where-it-should-go); break an epic down only when asked.

## Model

- The maintainer runs the work in this repository with Claude Sonnet 5.5 at medium effort.

## Scope

- Only architecture topics are documented: changes to how an application is built or how it works. Organizational matters (naming, branding, repository texts) are left out, also when they are open backlog issues.
