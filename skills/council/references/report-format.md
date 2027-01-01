# Council report

```markdown
# <icon> <Ship | Ship with changes | Rework | Do not proceed> · <0–10>/10

*Chair's verdict (<chair model>), from <n> reviews< and peer ranking>.*

<One sentence on viability.>

## Must fix
1. **<Problem in a few words>** · <n>/<total> agree\
   `<file:line>` · Raised independently by <models> · Confirmed by <models>\
   <Why it matters, one or two sentences.>\
   **Fix:** <concrete fix>

## Should fix
1. **<Problem>** · <n>/<total> agree\
   …

## Could improve
1. **<Problem>** · <n>/<total> agree\
   …

## Disputed
- <icon> "<claim>" (<model>) — <outcome and why>

## Not verified
- <What no one could check, and why it matters> (<models>)

## Strengths
- …

## Council
| Model | Deeper on | Peer score (0–10) |
|---|---|---|
| <model> | <emphasis> | <score, N/A or UNAVAILABLE> |

👑 **Chair:** <model>

Missing: <provider (why)>, …

---
Full transcript: `<path>`
```

- **Verdict:** apply the first matching criterion. 🛑 Do not proceed if the approach is fundamentally unsuitable, ⚠️ Rework for blockers or substantial changes, ✅ Ship with changes for major findings without blockers, otherwise ✅ Ship (minor suggestions are fine). Score viability separately using judgement, not a conversion table.
- **Sections by severity:** Must fix holds blockers (it would break, lose data, expose a vulnerability or otherwise shouldn't ship as is), Should fix holds major findings (real problems that don't block shipping) and Could improve holds minor ones (polish and nice-to-haves). The section is the severity, so don't tag findings with it. Use the chair's own judgement of severity, not the highest a reviewer gave.
- **Findings:** use the same format in every severity section, highest agreement first. End continued lines with `\`. Leave out "and peer ranking" in the introduction when ranking didn't run.
- **Attribution:** group labels by `Raised independently by` (Stage 1), `Raised during peer review by` (new Stage 2 discoveries) and `Confirmed by` (explicitly verified in a critique). Omit empty groups. Count each reviewer once, in the first applicable group. Neither silence nor ranking counts. For example, `3/3 agree` might mean `Raised independently by A, B · Confirmed by C`, not three independent discoveries.
- **Agreement:** the numerator is the number of distinct labels across those groups; the denominator is all returned Stage 1 reviews, including authors of missing critiques but not `UNAVAILABLE` reviewers. A new finding from ranker C alone is `1/3 agree` in a three-review council, even if the chair verifies it. For chair-only findings write `Raised by the chair` without a count.
- **Not verified:** the reviewers' open questions, and anything the chair couldn't check either, that could change the verdict: for example untested paths, runtime behaviour or files no one could read. Leave out ones the chair resolved, and trivia. This keeps gaps in what the council checked visible, rather than letting a clean report imply full coverage.
- **Empty sections:** if there's nothing to must-fix, replace that section with the line `No blockers.` Leave out Should fix, Could improve, Disputed, Not verified or Strengths when they're empty.
- **Disputed icons:** ⚠️ unconfirmed (noted elsewhere if relevant), ❌ rejected, ✅ confirmed but not a problem. Group the items in that order, from most to least likely to need action.
- **Council table:** order the reviewers by peer score, highest first (ties in label order), then `N/A`, then `UNAVAILABLE`. Leave out the Peer score column when Stage 2 ranking didn't run (`--light` or only 2 reviews), and the "Missing" line if every provider had a reviewer or the user named the models.

Keep it brief: link to `file:line` rather than quoting code. The orchestrator saves the transcript and fills in its path.
