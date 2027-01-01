# State and copy review examples

These fictional examples demonstrate decisions, not universal strings. Keep any additional context required by the actual behavior.

| Before | Better default, when true | Where the detail goes |
|---|---|---|
| “Recording > Run details > Route details” plus metric labels and several prose paragraphs | “Route,” route visual, distance, pace, short coverage/gap label | Exact sample count, timing basis, and measurement explanation behind Details |
| “You did not record any heart rate information. This session contains a recorded route...” | Duration, useful route card, “No heart rate recorded” | No fake zones or zero BPM; more detail only if useful |
| “In order to configure your desired option, please choose...” | Short label and the real control | Inline help only when choice is unfamiliar |
| “Your route was kept on your phone” during disk-write failure | “Not saved · Retry” if storage is actually pending | Confirmation when successful; clarify if an export succeeded separately |
| “Send to [fitness service]” when the app only creates a file | “Share workout file,” with supported format and truthful optional import guidance | Manual destination instructions; no implication of a verified integration |
| “No sharing happens” when a location or health permission has already been granted | Specific scope and destination, explicit opt-in and controls | Full purpose and deletion/retention information in the appropriate permission/decision flow |

**Review questions:** Can a person tell what happened, what was measured, what is unknown, what leaves their device, what they can do, and what happens if they decline? If not, the UI is too minimal. Check a real user journey and large text before approving a reduction.
