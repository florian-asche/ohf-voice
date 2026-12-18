# Suggestions

Ideas that go beyond the text of the filed backlog issues. None of them is decided or implemented. Ordered by the [epics](README.md#epics); issues and sub-issues are not planned yet.

| Epic | Suggestion | Idea by | Where raised | Affects | Status |
|---|---|---|---|---|---|
| Timers | [Voice PE loads its timers at start, like LVA](timers.md#voice-pe-loads-its-timers-at-start-suggestion) | florian-asche | this repository | ESPHome, Voice PE | Gap seen in the code, not tested |
| Audio transport | [Stream the answer audio instead of fetching and playing a file](#streaming-answer-audio) | florian-asche | [comment on backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139#issuecomment-7856233367) | ESPHome, Voice PE, Home Assistant | Waiting for an answer |
| Device setup | [Device setup that sets gain, echo cancellation and more automatically](#automatic-device-setup) | florian-asche | this repository | Satellites, setup wizard | Idea |

## Streaming answer audio

Comment on [backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139) (2026-12-18), by florian-asche:

> If you work on this, just want you to think about the following: The incubator is streaming its audio. This one is downloading file and playing it. I hope that we can get an answer to if we want to change that in the future or not.

The issue itself is about which URL a satellite gets: with TLS in Home Assistant it may receive the external URL, cannot reach it and stays silent ([core#195855](https://github.com/home-assistant/core/pull/195855), open).

| | ESPHome media player today | [Voice Incubator](../components/voice-incubator/behavior.md) |
|---|---|---|
| Answer audio | Home Assistant sends a URL, the device fetches it over HTTP | The app pushes `AUDIO_OUT` over the satellite's existing connection, played as it arrives |
| Needs | A URL the device can reach and whose certificate it trusts | Only the connection that is already open |
| Long answers | The URL can deliver audio while it is still being synthesized | Spoken sentence by sentence |

So the difference is mainly the second connection, not waiting for the whole file. Streaming over the existing connection would make the problem of #139 disappear for answers.

To consider: [core#197780](https://github.com/home-assistant/core/pull/197780) (part of [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144)) goes the other way and deprecates streamed answer audio for the ESPHome `speaker:` in favor of a media player.

Open question: should satellites get answer audio as a stream over their connection in the future, or stay with URLs?

## Automatic device setup

Setting up a satellite measures the device and its room and sets the audio settings itself: microphone gain, echo cancellation, noise suppression and more.

- Today: [LVA](../components/linux-voice-assistant/behavior.md) has mic volume, noise suppression and auto gain as settings to choose by hand; on [Voice PE](../components/voice-pe/behavior.md) the XMOS chip does this in fixed firmware.
- Related: setup wizard ([backlog#140](https://github.com/OHF-Voice/backlog-issues/issues/140)), audio pipeline ([backlog#88](https://github.com/OHF-Voice/backlog-issues/issues/88)), Voice PE audio fixes ([backlog#145](https://github.com/OHF-Voice/backlog-issues/issues/145)).
- To consider: [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144) removes the gain and noise suppression settings in Home Assistant, so this would live on the device or in a voice app.
