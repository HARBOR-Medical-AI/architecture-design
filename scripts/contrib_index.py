#!/usr/bin/env python3
"""Generate an index of the notes in the free ``contrib/`` directory.

Notes in ``contrib/`` carry no required metadata, so the index takes what it
shows from elsewhere: the title from the first heading of the file, and the
author and dates from the git history. A note that has never been committed
is listed as uncommitted.

Key components:
    - History: who first committed a note, and when it was first and last touched.
    - Note: one note, with its title and history.
    - title_extract: find the title of a note in its text.
    - history_read: read a note's history from git.
    - notes_collect: gather every note in a directory.
    - index_render: render the notes as an AsciiDoc table.
    - main: command-line entry point.

Typical usage:
    python3 scripts/contrib_index.py contrib > build/contrib-index.adoc

Dependencies:
    Standard library and the ``git`` command. Notes are ``.adoc`` or ``.md``
    files directly inside the directory; files named ``README`` are skipped.
    Built notes are assumed to be ``<file name>.html`` beside the index, the
    file name kept whole so ``idea.md`` and ``idea.adoc`` stay apart.
"""

from __future__ import annotations

import subprocess
import sys
import urllib.parse
from dataclasses import dataclass
from pathlib import Path

NOTE_SUFFIXES: frozenset[str] = frozenset({".adoc", ".md"})
SKIPPED_STEM: str = "README"
TITLE_MARKERS: tuple[str, ...] = ("= ", "# ")
UNCOMMITTED: str = "uncommitted"
FIELD_SEPARATOR: str = "\t"
EXIT_CLEAN: int = 0
EXIT_USAGE: int = 2


@dataclass(frozen=True)
class History:
    """Who first committed a note, and when it was first and last touched.

    Attributes:
        author: Name of the author of the first commit, or ``UNCOMMITTED``.
        dateAdded: Date of the first commit, ``YYYY-MM-DD``, or empty.
        dateTouched: Date of the latest commit, ``YYYY-MM-DD``, or empty.

    Example:
        >>> History(author="A. Author", dateAdded="2026-12-01", dateTouched="2026-12-07").author
        'A. Author'
    """

    author: str
    dateAdded: str
    dateTouched: str


@dataclass(frozen=True)
class Note:
    """One note, with its title and history.

    Attributes:
        path: Path of the note file.
        title: Title shown in the index.
        history: Author and dates from git.

    Example:
        >>> history = History(author="A. Author", dateAdded="", dateTouched="")
        >>> Note(path=Path("contrib/idea.md"), title="Idea", history=history).title
        'Idea'
    """

    path: Path
    title: str
    history: History


def title_extract(text: str, fallback: str) -> str:
    r"""Find the title of a note in its text.

    Args:
        text: Contents of the note.
        fallback: Title to use when the note has no top-level heading.

    Returns:
        The text of the first AsciiDoc (``= ``) or Markdown (``# ``) top-level
        heading, or ``fallback`` if there is none.

    Example:
        >>> title_extract("= Caching idea\n\nBody.", "caching")
        'Caching idea'
        >>> title_extract("No heading here.", "caching")
        'caching'
    """
    for line in text.splitlines():
        for marker in TITLE_MARKERS:
            if line.startswith(marker) and line[len(marker) :].strip():
                return line[len(marker) :].strip()
    return fallback


def history_parse(log: str) -> History:
    r"""Build a history from git log output.

    Args:
        log: Output of ``git log --format=%an<TAB>%as``, newest commit first.

    Returns:
        The first author with the first and latest dates. An uncommitted
        history if the log is empty.

    Example:
        >>> history_parse("B. Editor\t2026-12-07\nA. Author\t2026-12-01\n")
        History(author='A. Author', dateAdded='2026-12-01', dateTouched='2026-12-07')
        >>> history_parse("").author
        'uncommitted'
    """
    lines: list[str] = [line for line in log.splitlines() if FIELD_SEPARATOR in line]
    if not lines:
        return History(author=UNCOMMITTED, dateAdded="", dateTouched="")
    author, dateAdded = lines[-1].split(FIELD_SEPARATOR, 1)
    dateTouched: str = lines[0].split(FIELD_SEPARATOR, 1)[1]
    return History(author=author, dateAdded=dateAdded, dateTouched=dateTouched)


def history_read(path: Path) -> History:
    """Read a note's history from git.

    Args:
        path: Path of the note file, inside a git working tree.

    Returns:
        The note's history. An uncommitted history if the file is untracked
        or git is unavailable.

    Example:
        >>> history_read(Path("contrib/idea.md"))  # doctest: +SKIP
        History(author='A. Author', dateAdded='2026-12-01', dateTouched='2026-12-07')
    """
    command: list[str] = ["git", "log", "--follow", f"--format=%an{FIELD_SEPARATOR}%as", "--"]
    try:
        completed: subprocess.CompletedProcess[str] = subprocess.run(
            [*command, str(path)], capture_output=True, text=True, check=False
        )
    except OSError:
        return history_parse("")
    return history_parse(completed.stdout)


def notes_collect(directory: Path) -> list[Note]:
    """Gather every note in a directory.

    Args:
        directory: The free contribution directory.

    Returns:
        The notes, most recently touched first, uncommitted notes ahead of
        committed ones. Empty if the directory holds no notes.

    Example:
        >>> [note.title for note in notes_collect(Path("contrib"))]  # doctest: +SKIP
        ['Caching idea']
    """
    notes: list[Note] = []
    for path in sorted(directory.iterdir()):
        if path.suffix not in NOTE_SUFFIXES or path.stem == SKIPPED_STEM or not path.is_file():
            continue
        text: str = path.read_text(encoding="utf-8", errors="replace")
        notes.append(
            Note(path=path, title=title_extract(text, path.stem), history=history_read(path))
        )
    return sorted(notes, key=lambda note: note.history.dateTouched or "9999", reverse=True)


def index_render(notes: list[Note]) -> str:
    """Render the notes as an AsciiDoc document holding one table.

    Args:
        notes: Notes in the order they should be listed.

    Returns:
        AsciiDoc source. A document saying there are no notes if ``notes`` is
        empty.

    Example:
        >>> history = History(author="A. Author", dateAdded="2026-12-01", dateTouched="2026-12-07")
        >>> note = Note(path=Path("contrib/idea.md"), title="Idea", history=history)
        >>> print(index_render([note]).splitlines()[-2])
        | link:idea.md.html[Idea] | A. Author | 2026-12-01 | 2026-12-07 | `contrib/idea.md`
    """
    lines: list[str] = ["= Notes in contrib", ""]
    if not notes:
        return "\n".join([*lines, "No notes yet.", ""])
    lines += [
        '[cols="4,2,1,1,3",options="header"]',
        "|===",
        "| Note | Author | Added | Touched | File",
    ]
    for note in notes:
        history: History = note.history
        link: str = f"link:{urllib.parse.quote(note.path.name)}.html[{note.title}]"
        lines.append(
            f"| {link} | {history.author} | {history.dateAdded} | {history.dateTouched} "
            f"| `{note.path.as_posix()}`"
        )
    return "\n".join([*lines, "|===", ""])


def main() -> int:
    """Print the index of the directory named on the command line.

    Returns:
        ``EXIT_CLEAN`` on success, ``EXIT_USAGE`` if no directory was named.

    Example:
        >>> sys.argv = ["contrib_index.py", "contrib"]  # doctest: +SKIP
        >>> main()  # doctest: +SKIP
        0
    """
    if len(sys.argv) != 2:
        print("usage: contrib_index.py DIRECTORY", file=sys.stderr)
        return EXIT_USAGE
    print(index_render(notes_collect(Path(sys.argv[1]))), end="")
    return EXIT_CLEAN


if __name__ == "__main__":
    raise SystemExit(main())
