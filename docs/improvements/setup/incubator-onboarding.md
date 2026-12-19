# Onboarding for new Voice Incubator users

🟣 idea · Epic: 🔧 Device setup · Idea by florian-asche

| Today | Wanted |
|---|---|
| New users follow written steps across three repositories | Voice Incubator guides them through setup, the first satellite, first commands and room names |

## 1. Current state

Setup is described in the [app's documentation](https://github.com/OHF-Voice/app-voice-incubator) and done by hand:

1. Pick the language on the app's Configuration tab, if it is not English.
2. Start the app; it downloads its speech models on first start.
3. Install the integration through HACS as a custom repository and restart Home Assistant.
4. Flash a Voice PE from the install page and give it the Wi-Fi.

Then commands, names and satellites are set up in the app.

```mermaid
flowchart LR
  L["Language"] --> A["Start app, models download"] --> I["Install integration (HACS)"] --> F["Flash Voice PE"] --> C["Commands, names, satellites"]
```

## 2. What changes

The onboarding in the [Voice Incubator app](../../components/voice-incubator/behavior.md) leads through:

| # | Step | Result |
|:-:|---|---|
| 1 | Setup | Language, models and integration are in place |
| 2 | First satellite | A Voice PE is flashed, on the Wi-Fi and connected |
| 3 | First commands | The user has commands that work |
| 4 | Room names | Areas have the names people say |

Open: where the onboarding starts, and how much of the steps done outside the app (HACS, flashing) it can take over.

Related: [A better setup wizard](setup-wizard.md), [Audio settings set themselves](automatic-audio-settings.md).

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  N["New user"]:::now --> S["Setup"]:::idea --> F["First satellite"]:::idea --> C["First commands"]:::idea --> R["Room names"]:::idea
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

A new user gets to a working voice satellite without piecing the steps together.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-setup)
