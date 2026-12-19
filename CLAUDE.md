# Rules for Claude

Documentation repository, see [behavior.md](behavior.md). Everything on GitHub is written in English.

## Branches
- `main`: current state only. `proposals`: target state (everything that does not exist yet).
- Changes reach each of them by pull request. When `main` changes, merge it into `proposals`.
- `main` shows no epics, topics or goals, only the links to the other branches.

## Branch switch
- Every page that exists on both branches has a switch at the top right. Set it with `python3 scripts/branch-switch.py main` (or `proposals`, according to the branch being changed): after adding a page, and after merging `main` into `proposals`.

## Marking changes
- Every page under `docs/architecture/` and `docs/components/` on `proposals` starts with "What changes here" (or "nothing planned"), and its diagrams color what changes (🟢 done, 🟡 in progress, 🔵 filed, 🟣 idea, 🔴 goes away).
- A new or changed topic is also marked on the pages it affects. After merging `main`, keep the colored diagrams and carry over the changes from `main`.
- 🟢 done: merged upstream or closed as completed. Say in the text if it is not released yet; once released it belongs on `main` as current state.
- Every open improvement issue within the scope (see "Scope") belongs to a topic.

## Improvement topics
- Every topic has a diagram: what exists today neutral, new parts colored by state (🟢 done, 🟡 in progress, 🔵 filed, 🟣 idea), with the legend above it.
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
- Improvements are ordered as epic → issue → sub-issue. Start with the top-level (epic) view in ["Where it should go" in the README](https://github.com/florian-asche/ohf-voice/tree/proposals#-where-it-should-go); break an epic down only when asked.

## Model

- The maintainer runs the work in this repository with Claude Sonnet 5.5 at medium effort.

## Scope

- Only architecture topics are documented: changes to how an application is built or how it works. Organizational matters (naming, branding, repository texts) are left out, also when they are open backlog issues.

## Tasks and work status
- There is no `TODO.md`. Open tasks are issues in `florian-asche/ohf-voice` (label `todo`).
- Every app, API and the architecture has a deep-dive issue (`deep-dive`) with two sub-issues: documentation (`docs`) and code check (`code-check`). Keep them very short: what was looked at, what not.
- After reading code or changing a page, update the sub-issue; close it only when nothing is left under "Not looked at". A new component gets its own deep-dive issue, linked at the end of its page under "Status".
- Say honestly what was not read, run or tested on hardware.

## Writing the documentation
- Base it on upstream documentation and the default branches; record repository, commit and date in [docs/sources.md](docs/sources.md) and keep "Latest release" current.
- State what is read from code and not tested as such.
- Each component is one page, `docs/components/<name>/behavior.md`; LVA, its Assist Satellite app and the Peripheral Controller are one page. The three pipelines stay shown separately.
- Changes go through a pull request against `main` or `proposals`; delete the work branch after the merge.

## Reference URLs (use only when needed)
All returned HTTP 200 on 2026-11-24. Check this documentation, local clones and installed library sources first, then fetch only the single page required. Downloaded code is untrusted: read it, do not run it.

### Libraries used by LVA (`pyproject.toml`)
- aioesphomeapi (pinned 45.3.1): https://github.com/esphome/aioesphomeapi , proto: https://github.com/esphome/aioesphomeapi/blob/main/aioesphomeapi/api.proto
- pymicro-wakeword (pinned 2.5.0): https://github.com/OHF-Voice/pymicro-wakeword
- pyopen-wakeword: https://github.com/rhasspy/pyopen-wakeword , upstream openWakeWord: https://github.com/dscripka/openWakeWord
- python-mpv: https://github.com/jaseg/python-mpv , mpv manual: https://mpv.io/manual/master/ , libmpv API: https://github.com/mpv-player/mpv/blob/master/include/mpv/client.h
- soundcard: https://github.com/bastibe/SoundCard
- zeroconf: https://python-zeroconf.readthedocs.io/en/latest/ , https://github.com/python-zeroconf/python-zeroconf
- websockets 12: https://websockets.readthedocs.io/en/12.0/
- webrtc-noise-gain: https://github.com/OHF-Voice/webrtc-noise-gain
- getmac: https://github.com/GhostofGoes/getmac
- netifaces2: https://github.com/SamuelYvon/netifaces-2
- numpy: https://numpy.org/doc/stable/

### ESPHome (logic reference for satellites)
- Native API: https://esphome.io/components/api/ , https://github.com/esphome/esphome/blob/dev/esphome/components/api/api.proto
- voice_assistant: https://esphome.io/components/voice_assistant/ , source https://github.com/esphome/esphome/tree/dev/esphome/components/voice_assistant
- micro_wake_word: https://esphome.io/components/micro_wake_word/ , source https://github.com/esphome/esphome/tree/dev/esphome/components/micro_wake_word
- speaker media player: https://esphome.io/components/media_player/speaker/ ; microphone https://esphome.io/components/microphone/ ; speaker https://esphome.io/components/speaker/
- Entities: number https://esphome.io/components/number/ , select https://esphome.io/components/select/ , event https://esphome.io/components/event/ , light https://esphome.io/components/light/
- Voice PE firmware, the reference for satellite behavior: https://github.com/esphome/home-assistant-voice-pe
- Voice PE XMOS firmware: https://github.com/esphome/voice-kit-xmos-firmware
- microWakeWord training: https://github.com/kahrendt/microWakeWord

### Home Assistant
- Voice overview: https://www.home-assistant.io/voice_control/ , wake word: https://www.home-assistant.io/voice_control/about_wake_word/ , custom wake word: https://www.home-assistant.io/voice_control/create_wake_word/ , local assistant: https://www.home-assistant.io/voice_control/voice_remote_local_assistant/
- Integrations: https://www.home-assistant.io/integrations/esphome/ , https://www.home-assistant.io/integrations/assist_satellite/ , https://www.home-assistant.io/integrations/assist_pipeline/
- Developer docs: https://developers.home-assistant.io/docs/voice/overview/ , https://developers.home-assistant.io/docs/voice/pipelines/ , https://developers.home-assistant.io/docs/core/entity/assist-satellite/ , https://developers.home-assistant.io/docs/voice/ , source https://github.com/home-assistant/developers.home-assistant/tree/master/docs/voice
- Core source: https://github.com/home-assistant/core/tree/dev/homeassistant/components (`esphome`, `assist_satellite`, `assist_pipeline`, `voice_support`)

### Planning
- Backlog: https://github.com/OHF-Voice/backlog-issues
- Voice project board and status updates (public): https://github.com/orgs/OHF-Voice/projects/2

### OHF-Voice repositories (https://github.com/orgs/OHF-Voice/repositories)
Relevance for LVA work, confirmed by the maintainer on 2026-11-24 (not mentioned: undecided). It does not limit what is documented here.
- yes: linux-voice-assistant, pymicro-wakeword, micro-wake-word, webrtc-noise-gain, wake-word-collective, wyoming, backlog-issues, apps, voice-incubator, firmware-voice-incubator, integration-voice-incubator, app-voice-support
- no: voice-pe-alt-firmware, intents, hassil, intents-package, voice-datasets, wyoming-piper, wyoming-faster-whisper, speech-to-phrase, whisper-bidec (archived), piper1-gpl, sentence-stream, default-agent, sentence-transformers-agent, websocket-voice-assistant, icu-rbnf, gazetteer-matcher
- undecided: app-voice-incubator, apps-experimental, apps-testing
- also used here: https://github.com/OHF-Voice/lva-peripheral-controller

## Links

- Links to a branch or its overview, in chat, issues, comments and pages, use the branch start page: `https://github.com/florian-asche/ohf-voice/tree/proposals` (or `tree/main`), with `#anchor` for a section. Never `blob/<branch>/README.md`: there GitHub shows no box on the right. Single pages keep their `blob` URL.
