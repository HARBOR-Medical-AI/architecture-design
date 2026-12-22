# Instructions for software agents

This file is for coding and writing agents (Claude Code, Codex, Copilot and similar) that work in this repository. It only points to the rules people follow; the linked documents are authoritative. Read them before writing.

## Format

- Write new documents in AsciiDoc (`.adoc`), including notes under `contrib/`. `make new TITLE="My idea"` creates `contrib/my-idea.adoc`. Markdown is accepted in `contrib/` from people who prefer it, but an agent has no reason to choose it. [docs/why-asciidoc.adoc](docs/why-asciidoc.adoc) gives the reasons and a side-by-side table of the two syntaxes.
- Start a document with `= Title` and, on the next line, `ifndef::root[:root: ../]` with one `../` per directory level below the repository root. Link to other documents as `xref:{root}decisions/0003-identity-mint-authority.adoc[decision 0003]`, so the link works on GitHub and in the built site.
- Keep each paragraph on one source line, with a blank line between paragraphs.
- Do not commit generated HTML, LaTeX or PDF. They go under the ignored `build/` directory.

## Where a change goes

- `contrib/`: notes, reviews and proposals. Plain text only. This is the right place when unsure.
- `decisions/`: one record per design question. The chief architect opens records; a contribution supplies evidence and links to the record it bears on. See [docs/decisions.adoc](docs/decisions.adoc).
- `architecture/`: the design of record. Change it only on a branch, in a pull request against `main`, with review by the component lead. See [docs/hygiene.adoc](docs/hygiene.adoc).

[guidelines/README.adoc](guidelines/README.adoc) covers all of this in more detail, and [docs/writing-style.adoc](docs/writing-style.adoc) sets the form of an architecture chapter.

## Writing

- Distinguish what an existing system does from what someone proposes to build, and cite the source of each technical claim. Cite this repository as a path, and pin anything outside it to a commit or a version.
- Avoid em dashes, stock transitions and lists that exist only for rhythm.
- Use the terms in [docs/glossary.adoc](docs/glossary.adoc).
- Say in the document that an agent helped write it, and which claims a person has checked.

## Before committing

- `asciidoctor --failure-level WARN <file>` must pass for every file you changed. `make contrib` builds the notes; `make` builds everything ([docs/building.adoc](docs/building.adoc)).
- `make reuse` must pass. [REUSE.toml](REUSE.toml) declares the license of every file, so a new file needs no header unless its license differs.
- `make check` when you changed anything under `scripts/`.
