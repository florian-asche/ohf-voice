# Commands depend on the context

🟣 idea · Epic: 💬 Conversation · Idea by florian-asche · Raised in [intents#4289](https://github.com/OHF-Voice/intents/pull/4289) (closed, not merged)

| Today | Wanted |
|---|---|
| A short command always means the same | It depends on the situation: "stop" pauses media if something plays, otherwise it cancels the request |

## 1. Current state

A bare "stop" is matched to `HassMediaPause`; saying it does not cancel a request in German. Devices also have a local stop word: on [Voice PE](../../components/voice-pe/behavior.md) and [LVA](../../components/linux-voice-assistant/behavior.md) it ends a ringing timer or a long reply and never reaches the [intents](../../components/intents/behavior.md).

```mermaid
flowchart LR
  S["Spoken: stop"] --> I["Intent matching"] --> P["HassMediaPause"]
```

## 2. What changes

Context-dependent sentences: the same short command can mean different things depending on the situation. The maintainer supports this general approach as described in a [comment by hecktech27](https://github.com/OHF-Voice/intents/pull/4289#issuecomment-6402911218). "stop" is the first case.

The rule, in the maintainer's words:

- Music is playing in the **area** that was spoken in: certain commands are active and preferred.
- No music is playing there: they are not.

What plays in other areas does not count. Which commands belong to the music set is open.

| Priority | Condition | "stop" is handled as |
|:-:|---|---|
| 1 | A media player in the same area is playing | `HassMediaPause`, as today |
| 2 | Nothing is playing in that area | `HassNevermind`, the request is cancelled |

Nobody loses the current behavior. Explicit phrases such as "Musik stoppen" or "Pause" stay as they are.

- A priority for sentences that two intents share, in the sentence files.
- Speech-to-text and Speech-to-Phrase have to handle it too; a proof of concept is to be checked with synesthesiam.

Second case from the [same comment](https://github.com/OHF-Voice/intents/pull/4289#issuecomment-6402911218): in German, "weiter" triggers `MediaPlay`, while `MediaNext` would be equally valid. It stayed as it was to avoid a breaking change; context could resolve this. How common such cases are in other languages is open.

The first proposal moved "stop" to `HassNevermind` only. Reviewers objected that it replaces existing behavior.

Related: [Media player independent from voice](../architecture/separate-media-player.md) (who knows what is playing). [backlog#133](https://github.com/OHF-Voice/backlog-issues/issues/133) is a different topic: it moves sentence triggers to the conversation agent.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  S["Spoken: stop"]:::now --> I["Intent matching"]:::now
  I --> Q{"Is media playing in this area?"}:::idea
  Q -->|yes| P["HassMediaPause"]:::now
  Q -->|no| N["HassNevermind"]:::idea
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

"stop" means "be quiet", whatever is making the noise.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-conversation)
