# Audio processing in the app

🔵 filed as issue · Epic: 🎚️ Audio and speech-to-text · Issues: [#88](https://github.com/OHF-Voice/backlog-issues/issues/88), [#42](https://github.com/OHF-Voice/backlog-issues/issues/42)

| Today | Wanted |
|---|---|
| Fixed in firmware or per device | Gain and noise filtering, later speaker direction |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  MIC["Microphone"]:::now --> P["Processing per device or firmware"]:::now --> HA["Recognition"]:::now
  MIC -.-> G["Voice app: gain and noise filter"]:::filed -.-> HA
  G -.-> B["Later: speaker direction"]:::filed
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Fixed gain, WebRTC gain control and noise filtering, as [LVA](../../components/linux-voice-assistant/behavior.md) does; speaker identification and beamforming ([LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551)) later. Also to evaluate: the XMOS XVF3800 audio chip ([#42](https://github.com/OHF-Voice/backlog-issues/issues/42)).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-audio)
