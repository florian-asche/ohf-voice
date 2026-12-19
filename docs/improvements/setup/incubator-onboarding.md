# Onboarding for new Voice Incubator users

🟣 idea · Epic: 🔧 Device setup · Idea by florian-asche

| Today | Wanted |
|---|---|
| New users follow written steps across three repositories | New users are onboarded in Voice Incubator |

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

| Part | Change |
|---|---|
| [Voice Incubator app](../../components/voice-incubator/behavior.md) | Onboarding for new users |

Open: what the onboarding covers (for example the steps above, a first satellite, first commands, names of areas and devices) and where it starts.

Related: [A better setup wizard](setup-wizard.md), [Audio settings set themselves](automatic-audio-settings.md).

## 3. Target state

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  N["New user"]:::now --> O["Onboarding in Voice Incubator"]:::idea --> R["First satellite answers"]:::now
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

A new user gets to a working voice satellite without piecing the steps together.

[← All improvements](../../../README.md#epic-setup)
