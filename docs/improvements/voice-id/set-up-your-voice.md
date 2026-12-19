# Set up your voice

🔵 filed as issue · Epic: 🧑 Voice ID · Issues: [#128](https://github.com/OHF-Voice/backlog-issues/issues/128)

| Today | Wanted |
|---|---|
| The pipeline does not know who speaks | Each person sets up Voice ID, data stays local |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  P["Person in Home Assistant"]:::now -.-> E["Set up Voice ID"]:::filed
  S["Satellite audio"]:::now --> R["Voice app recognizes the person"]:::filed
  E -.-> R
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

The [Voice Incubator](../../components/voice-incubator/behavior.md) already identifies speakers ([flow 4](../../architecture/flows.md#4-voice-command-with-the-voice-incubator)).

- Set up from the person dialog or the voice assistant settings.
- Unknown voices keep working as today.
- Voice prints stay local; removing Voice ID deletes them.
- Open: where the person speaks during setup (satellite, phone or browser).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-voice-id)
