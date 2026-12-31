---
name: narrative
description: Storyboard an architecture chapter by interview. Asks the author one question per section (spine, reader, words, each heading of the chapter's template, outside, voice, sources) and writes a short, bulleted `narrative.md` from the answers. Use when asked to start, draft, redo or check a chapter's narrative, or before writing any chapter prose that has no approved narrative. Pass a chapter name or path; pass `check <chapter>` to audit an existing narrative instead.
---

# Narrative: storyboard a chapter by interview

A narrative is the storyboard of a chapter. It is short, close to a list of bullets, one sentence a bullet, and the chapter's `.adoc` is written from it afterwards. The rule is in `docs/writing-style.adoc`, section "The narrative comes first". Read that section before you start. If it and this file disagree, the guide wins; say so.

The author decides what the chapter says. You ask, propose, and write down. You do not compose the argument and present it for approval afterwards: a long draft the author must read is the failure this skill exists to prevent.

## Arguments

- `<chapter>`: a chapter name (`deployment`) or a path. The file is `architecture/<chapter>/narrative.md` unless the author names another.
- `check <chapter>`: do not interview. Go to "Check mode".
- Nothing: ask which chapter.

## Before the first question

1. Read the guide section named above.
2. Read what exists for the chapter: its directory, its `README.adoc`, any narrative already there, and the decisions in `decisions/` that name it. Read the sources the author points you to. Keep notes of what each source supports, with file and revision.
3. If a narrative already exists, ask whether to revise it section by section or start over. Never overwrite one without that answer.
4. Tell the author in two lines what you read and what you did not.

Do not read for long. The reading exists to make your proposed answers good, not to replace the author's.

## How to ask

- One question at a time, with `AskUserQuestion`, one question per call. Never batch.
- Each question carries two or three proposed answers drawn from what you read, each a sentence the author could accept as written. Put the one you think best first. The author can always type their own.
- Where you have nothing to propose, say so and ask the question open. Do not invent options to fill the dialog.
- Take the answer in the author's words. Tighten it to one sentence a bullet; do not expand it, soften it or add a claim they did not make.
- If an answer changes an earlier section, say which and fix it. Do not ask again what was already answered.
- If the author says "skip" or "later", write the bullet as `TODO:` with the question, and go on.
- After each section, write it to the file at once, so a stopped interview loses nothing. Show the bullets you wrote in a few lines and go to the next question without asking whether to continue.

## The order of questions

Frame first, then the arc under the template's headings, then the close. The questions for the arc come from the template file; the paper template is `templates/paper.md` in this skill's directory.

1. **Template.** Which template? Offer `paper` (the default for an architecture chapter). Other templates are added as files beside it; if the author names one that has no file, ask for its headings and what each is for, and use those.
2. **Spine.** In two or three sentences, what does this chapter claim?
3. **Reader.** Who is it for, and what do they want to know when they finish?
4. **Words.** Which few terms does it depend on, and what does each mean here? Propose the terms; the author fixes the meanings.
5. **The arc.** One question for each heading of the template, in the order the template file gives. A heading with several things to settle gets its follow-up questions one at a time, and no more than the template lists.
6. **Outside.** What does the chapter leave out, and where does that belong?
7. **Voice and length.** How should it sound, and how long may it be?
8. **Sources.** Show the list you gathered from the answers, each marked as in `bibliography/references.bib` or to add, and each claim bullet that still has none. Ask what is missing or wrong.
9. **Approval.** Show the whole file. Ask: approved, or what changes? Until the author says approved, the status line says it is not.

## What to write

Markdown. Each bullet on one line. No em dashes. Tool names in lowercase code type (`stratus`). Clipped sentences are fine; polish is not wanted.

```markdown
# <Chapter>: narrative

Status: not approved. Template: paper.

## Spine

- <one to three bullets>

## Reader

- <who, and what they want>

## Words

- <term>: <meaning>.

## Arc

### <Heading from the template>

- <one sentence saying what this part will say> [source: <short name>]
- Figure: <what it shows>.
- Listing: <what it shows>.

## Outside

- <what is left out> → <where it belongs>

## Voice and length

- <a line or two>

## Sources

- <short name>: <repository, file and revision, or URL>. In bibliography | to add.
```

Rules for bullets:

- One sentence. If it needs a second, it is two bullets or it is detail that belongs in the chapter.
- A bullet that states a fact ends with `[source: ...]`. A fact with no source ends with `[source: needed]`; never drop the marker and never cite something you have not opened. A conversation is not a source.
- A planned figure, listing or command-line session is a bullet that starts with `Figure:`, `Listing:` or `Session:`.
- What has not been built or run is said so in the bullet: `Proposed:` or `Not run:`.
- A whole narrative should fit on two screens. If a section passes six bullets, tell the author and ask which to cut or merge.

On approval, change the status line to `Status: approved by <name>, <date>. Template: <name>.` Do not write chapter prose as part of this skill.

## Check mode

Read the guide section and the narrative. Do not edit. Report, briefly:

- Parts of the frame that are missing.
- Headings that differ from the template's, or are out of order.
- Bullets longer than one sentence, and paragraphs of prose, with a count and the worst three.
- Claim bullets with no source marker.
- Whether it is marked approved.
- Whether the chapter's `README.adoc`, if it exists, has sections that serve no bullet.

End with one line: fit to write from, or not, and the smallest change that would make it so.
