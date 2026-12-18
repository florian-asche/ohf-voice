# Voice ID

Issues: [#128](https://github.com/OHF-Voice/backlog-issues/issues/128), [#129](https://github.com/OHF-Voice/backlog-issues/issues/129), [#130](https://github.com/OHF-Voice/backlog-issues/issues/130), [#131](https://github.com/OHF-Voice/backlog-issues/issues/131).

**Today:** the Home Assistant voice pipeline does not know who speaks. The [Voice Incubator](../components/voice-incubator/behavior.md) already identifies speakers ([flow 4](../architecture/flows.md#4-voice-command-with-the-voice-incubator)).

**Proposed:**

```mermaid
flowchart LR
  P["Settings: People<br/>set up Voice ID"] --> V[Voice app recognizes the person]
  V --> A["Activity shows who spoke (#129)"]
  V --> C["Custom sentences per person (#130)"]
  V --> T["Automations per person (#131)"]
```

- Set up from the person dialog or the voice assistant settings.
- Unknown voices keep working as today.
- Voice prints stay local; removing Voice ID deletes them.
- Open: where the person speaks during setup (satellite, phone or browser).
