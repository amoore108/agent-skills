# Council report

```markdown
# <icon> <Ship | Ship with changes | Rework | Do not proceed> · <0–10>/10

*Chair's verdict (<chair model>), from <n> reviews< and critiques>.*

<One sentence on viability.>

## Must fix
1. **<Problem in a few words>** · found by <n>, confirmed by <n>\
   `<file:line>` · Raised independently by <models> · Confirmed by <models>\
   <Why it matters, one or two sentences.>\
   **Fix:** <concrete fix>

## Should fix
1. **<Problem>** · found by <n>, confirmed by <n>\
   …

## Could improve
1. **<Problem>** · found by <n>, confirmed by <n>\
   …

## Disputed
- <icon> "<claim>" (<model>) — <outcome and why>

## Not verified
- <What no one could check, and why it matters> (<models>)

## Strengths
- …

## Council
| Model | Extra depth |
|---|---|
| <model, plus UNAVAILABLE if it failed> | <emphasis, or –> |

👑 **Chair:** <model>

Missing: <provider (why)>, …

---
Full transcript: `<path>`
```

- **Verdict:** apply the first matching criterion. 🛑 Do not proceed if the approach is fundamentally unsuitable, ⚠️ Rework for blockers or substantial changes, ✅ Ship with changes for major findings without blockers, otherwise ✅ Ship (minor suggestions are fine). Score viability separately using judgement, not a conversion table.
- **Sections by severity:** Must fix holds blockers (it would break, lose data, expose a vulnerability or otherwise shouldn't ship as is), Should fix holds major findings (real problems that don't block shipping) and Could improve holds minor ones (polish and nice-to-haves). The section is the severity, so don't tag findings with it. Use the chair's own judgement of severity, not the highest a reviewer gave.
- **Findings:** use the same format in every severity section, most independent discoveries first, then most confirmations. End continued lines with `\`. Leave out "and critiques" in the introduction with `--light`.
- **Attribution:** group labels by `Raised independently by` (Stage 1), `Raised during critiques by` (new Stage 2 discoveries) and `Confirmed by` (explicitly verified in a critique). Omit empty groups. Count each reviewer once, in the first applicable group. Silence doesn't count.
- **Counts:** the heading gives the size of each group, so confirmations aren't mistaken for independent discoveries. Leave out a count of 0. For example, a finding raised independently by A and B and confirmed by C is `found by 2, confirmed by 1`. A finding first raised in C's critique is `found by 1 during critiques`. For chair-only findings write `raised by the chair`. The introduction gives the number of reviews: all returned Stage 1 reviews, but not `UNAVAILABLE` reviewers.
- **Not verified:** the reviewers' open questions, and anything the chair couldn't check either, that could change the verdict: for example untested paths, runtime behaviour or files no one could read. Leave out ones the chair resolved, and trivia. This keeps gaps in what the council checked visible, rather than letting a clean report imply full coverage.
- **Empty sections:** if there's nothing to must-fix, replace that section with the line `No blockers.` Leave out Should fix, Could improve, Disputed, Not verified or Strengths when they're empty.
- **Disputed icons:** ⚠️ unconfirmed (noted elsewhere if relevant), ❌ rejected, ✅ confirmed but not a problem. Group the items in that order, from most to least likely to need action.
- **Council table:** list the reviewers in label order, then any marked `UNAVAILABLE`. Leave out the "Missing" line if every provider had a reviewer or the user named the models.

Keep it brief: cite `file:line`, relative to the repository root, rather than quoting code. The orchestrator saves the transcript and fills in its path.
