# Standalone Compose project as the default

🟡 in progress · Epic: 🏗️ Architecture and media · Idea by florian-asche · Raised in [local-audio-addon#69](https://github.com/music-assistant/local-audio-addon/pull/69) (open)

| Today | Wanted |
|---|---|
| `docker-compose.yml` builds [Local Audio](../../components/local-audio/behavior.md) from source | It runs the published image and is ready to use; building moves to `docker-compose.build.yml` |

## 1. Current state

The Home Assistant app is the packaged way to run it. Under Compose the image is built from the checkout.

```mermaid
flowchart LR
  C["docker-compose.yml"] --> B["Build from source"] --> P["Player"]
```

🟢 Done, merged and released, the base for this: a configurable port ([#66](https://github.com/music-assistant/local-audio-addon/pull/66)), the control socket in its own directory ([#67](https://github.com/music-assistant/local-audio-addon/pull/67)) and an optional regular user ([#68](https://github.com/music-assistant/local-audio-addon/pull/68)).

## 2. What changes

| Part | Change |
|---|---|
| `docker-compose.yml` | Standalone project: published image, control socket in a host directory, the host's Avahi, healthcheck, options in `.env` |
| `docker-compose.build.yml` | The former file, builds from source |
| Sound server | Opt-in; by default nothing from `/run/user` is mounted |
| `docker-examples/` | A ready PulseAudio setup, which does mount the user's runtime directory |

Under review: a maintainer's decision is pending. The pull request says the current files were not started; audio output, healthcheck, Avahi and a host reboot are untested.

## The same for all apps

🟣 idea by florian-asche ([comment on #69](https://github.com/music-assistant/local-audio-addon/pull/69)): a `docker-compose.yml` for every app (Speech-to-Phrase and more), with file names that work for all of them.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  C["docker-compose.yml<br/>published image"]:::wip --> P["Player"]:::now
  B["docker-compose.build.yml<br/>build from source"]:::wip --> P
  A["Other voice apps"]:::idea -.-> S["Same Compose layout"]:::idea
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

The apps run outside Home Assistant OS without building them, in the same way.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
