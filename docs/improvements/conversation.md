# Conversation

Issues: [#2](https://github.com/OHF-Voice/backlog-issues/issues/2), [#11](https://github.com/OHF-Voice/backlog-issues/issues/11), [#85](https://github.com/OHF-Voice/backlog-issues/issues/85), [#92](https://github.com/OHF-Voice/backlog-issues/issues/92), [#133](https://github.com/OHF-Voice/backlog-issues/issues/133). Today: [flow 5](../architecture/flows.md#5-follow-up-question), [intents](../components/intents/behavior.md).

| Subject | Today | Proposed |
|---|---|---|
| Follow-ups ([#2](https://github.com/OHF-Voice/backlog-issues/issues/2)) | If the answer is a question, the satellite listens again; automations can ask questions ([core#145233](https://github.com/home-assistant/core/pull/145233)) | Long term: talk and listen at the same time, like a phone call |
| Missing details ([#11](https://github.com/OHF-Voice/backlog-issues/issues/11)) | "Set a timer" lacks a duration and is not completed by a question from the built-in agent | The agent asks "For how long?" and takes the answer |
| Local engines ([#85](https://github.com/OHF-Voice/backlog-issues/issues/85)) | Sentence templates, optionally another agent | By hardware: templates and sentence transformers on small machines, templates and a local language model from Pi 5 up |
| Small model ([#92](https://github.com/OHF-Voice/backlog-issues/issues/92)) | – | Fine-tuned model as local intent engine |
| Sentence triggers ([#133](https://github.com/OHF-Voice/backlog-issues/issues/133)) | Matched by the pipeline, the agent does not know them | The agent matches them, so similar wording works too |
