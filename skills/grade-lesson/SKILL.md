---
name: grade-lesson
description: Grade a learner's answers to an LLM internals lesson, probe understanding, and record a passed or hold verdict. Use when the learner is ready to be graded, supplies quiz answers, requests a re-grade, or invokes grade-lesson. This workflow is the only writer of the lesson collection's _grades.md.
---

# Grade an LLM internals lesson

Assess whether the learner can reconstruct the mechanism, not merely repeat its
terminology. This workflow writes only `_grades.md`; never write `_progress.md`
or `_curriculum.md`, and never create or change a lesson schedule.

## Resolve the lesson source and profile

Use the configured or user-supplied lesson collection. Target distributions may
attach a private learner profile and source configuration; read them when present.
Do not assume the author's home directory, sandbox mount, or connected storage
exists on this instance. Discover available files/connectors and resolve the
configured collection before reading. Ask for the missing source only when it
cannot be resolved from available context.

If the source is missing, a lesson is empty, or the collection unexpectedly reads
as empty, report the access/sync issue. If there are conflicting grade files,
ask which is authoritative. Never choose a conflict twin silently. Supplied lesson
material can support a conversational assessment, but missing persistent grades
must be disclosed: do not claim a recorded verdict without a successful write.

## Identify the lesson and answers

1. Read `_progress.md` for `last_delivered_lesson` and `_grades.md` for the latest
   verdict, known weak spots, and learner background. Use the named lesson if
   the learner requests a different one.
2. If the latest grade already covers that lesson, clarify whether to re-grade
   or choose another; do not silently overwrite an earlier verdict.
3. Read the lesson, including `## Revisited` sections and all quiz questions.
4. Find answers before asking questions: first `NN-answers.md`, then inline
   answers under `## Quiz`, then the conversation. Work from existing answers;
   ask the original quiz questions only when no answers were supplied.

## Probe and decide

Probe thin, hedged, or plausible-sounding answers with a worked variation,
different numbers, or the effect of removing a component. Correct a definitional
slip in conversation; distinguish it from a confident answer based on a wrong
mechanism. Follow relevant tangents and record what was learned off syllabus.
Use the profile and grade history to calibrate vocabulary and mathematical depth.

Phrase probes plainly: label objects, split compound questions into separate
parts, restate needed numbers, and avoid pronouns that force the learner to infer
the referent. Explain notation when introducing it. Honor presentation preferences
from the learner profile. Probe previously recorded weak spots explicitly.

Use only `passed` or `hold`. Hold when the mechanism cannot be reconstructed,
reasoning is incorrect, or understanding remains uncertain. Name the specific
concept that needs more practice; a shaky pass compounds in later lessons.

## Record the verdict

Re-read the current grade file before updating to detect concurrent changes.
Append a new entry at the end of `## Log`, matching its existing format:

```markdown
### Lesson NN — Title — YYYY-MM-DD — passed|hold

<Specific ideas understood and the evidence.>

Missed: <The error and whether definitional or conceptual; on hold, name the
specific sub-concept to revisit.>

<Relevant off-syllabus discussion and implications for later lessons.>
```

Update `last_graded_date` on every recorded verdict. Increase
`highest_passed_lesson` only for a passed lesson above the current value. Update
known weak spots for recurring patterns, remove resolved ones with an explanation,
and preserve durable learning preferences in the existing background section.
Preserve unrelated grades and file formatting. Verify the saved entry by reading
it back; report write conflicts rather than overwriting another writer's work.

## Report

State the verdict and reasoning briefly, distinguish conversation-only assessment
from a persisted grade, and recommend the next learning step. After repeated
holds or consolidations, isolate the single weak concept. Do not promise that a
scheduled task will advance or reteach a lesson unless that task and its reading
of the grade source were independently verified on this instance.
