#!/usr/bin/env python3
r"""Repair citations in LaTeX generated from AsciiDoc or Markdown sources.

Authors cite with a LaTeX passthrough, ``pass:[\cite{key}]`` in AsciiDoc or a
bare ``\cite{key}`` in Markdown. On the AsciiDoc path the document goes through
DocBook and pandoc, which escapes the command into visible text
(``\textbackslash cite\{key\}``). This module turns those back into real
``\cite`` commands, appends the bibliography commands when the document cites
anything, and warns about keys that no BibTeX file defines. A citation shown as
an example, in inline code or a verbatim block, is left as written.

Key components:
    - Options: the command line, parsed.
    - Outcome: the repaired text and what was found in it.
    - Span: one stretch of the text that is code, not prose.
    - codeSpans_find: locate inline code and verbatim blocks.
    - citations_repair: turn escaped citations back into ``\cite`` commands.
    - citeKeys_extract: list the keys a LaTeX text cites.
    - bibKeys_parse: list the keys a BibTeX text defines.
    - keysMissing_find: cited keys that no BibTeX file defines.
    - bibliography_insert: add the bibliography commands before the end.
    - latex_process: all of the above on one LaTeX text.
    - main: command-line entry point.

Typical usage:
    python3 scripts/cites_fix.py build/tex/identity.tex bibliography/*.bib

Dependencies:
    Standard library only. BibTeX files are read for their entry keys and are
    expected next to the LaTeX file when it is compiled, under the same names.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DESCRIPTION: str = "Repair citations in pandoc-generated LaTeX and attach the bibliography."
BIBLIOGRAPHY_STYLE: str = "plain"
DOCUMENT_END: str = r"\end{document}"
EXIT_CLEAN: int = 0

ESCAPED_CITE_PATTERN: re.Pattern[str] = re.compile(
    r"\\textbackslash(?:\{\})?\s*\\?cite\\?\{([^{}]*?)\\?\}"
)
CITE_PATTERN: re.Pattern[str] = re.compile(r"\\cite\{([^{}]*)\}")
BIB_ENTRY_PATTERN: re.Pattern[str] = re.compile(r"^\s*@(\w+)\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
BIB_NON_ENTRIES: frozenset[str] = frozenset({"comment", "string", "preamble"})
INLINE_CODE_PATTERN: re.Pattern[str] = re.compile(r"\\texttt\{")
VERBATIM_PATTERN: re.Pattern[str] = re.compile(
    r"\\begin\{(verbatim|Verbatim|Highlighting|lstlisting)\}.*?\\end\{\1\}", re.DOTALL
)


@dataclass(frozen=True)
class Options:
    """The command line, parsed.

    Attributes:
        texPath: LaTeX file to repair in place.
        bibPaths: BibTeX files the document may cite from.
        style: BibTeX bibliography style to request.

    Example:
        >>> Options(texPath=Path("a.tex"), bibPaths=[], style="plain").style
        'plain'
    """

    texPath: Path
    bibPaths: list[Path]
    style: str


@dataclass(frozen=True)
class Outcome:
    """The repaired text and what was found in it.

    Attributes:
        text: LaTeX with citations repaired and the bibliography attached.
        citeKeys: Keys the document cites, sorted, each once.
        missingKeys: Cited keys that no BibTeX file defines, sorted.

    Example:
        >>> Outcome(text="", citeKeys=["a"], missingKeys=[]).citeKeys
        ['a']
    """

    text: str
    citeKeys: list[str]
    missingKeys: list[str]


@dataclass(frozen=True)
class Span:
    """One stretch of the text that is code, not prose.

    Attributes:
        start: Offset of the first character of the stretch.
        end: Offset just past its last character.

    Example:
        >>> Span(start=4, end=9).end
        9
    """

    start: int
    end: int


def _brace_match(text: str, openAt: int) -> int:
    r"""Find the end of the brace group that opens at an offset.

    Args:
        text: LaTeX source.
        openAt: Offset of an opening brace.

    Returns:
        The offset just past the matching closing brace, ignoring the escaped
        braces ``\{`` and ``\}``. The length of the text if the group never
        closes.
    """
    depth: int = 0
    position: int = openAt
    while position < len(text):
        character: str = text[position]
        if character == "\\":
            position += 2
            continue
        if character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                return position + 1
        position += 1
    return len(text)


def codeSpans_find(text: str) -> list[Span]:
    r"""Locate inline code and verbatim blocks.

    Args:
        text: LaTeX source.

    Returns:
        One span for each ``\texttt{...}`` group and each verbatim
        environment, in no particular order. Empty if there are none.

    Example:
        >>> codeSpans_find(r"a \texttt{b \{c\}} d")
        [Span(start=2, end=18)]
    """
    spans: list[Span] = [
        Span(start=match.start(), end=match.end()) for match in VERBATIM_PATTERN.finditer(text)
    ]
    for match in INLINE_CODE_PATTERN.finditer(text):
        spans.append(Span(start=match.start(), end=_brace_match(text, match.end() - 1)))
    return spans


def _position_checkIsCode(position: int, spans: list[Span]) -> bool:
    """Say whether an offset lies inside code.

    Args:
        position: Offset into the text the spans were found in.
        spans: Code spans of that text.

    Returns:
        True if any span contains the offset.
    """
    return any(span.start <= position < span.end for span in spans)


def _key_clean(key: str) -> str:
    r"""Undo the escaping pandoc applies inside a citation key.

    Args:
        key: One key as it appears in the generated LaTeX.

    Returns:
        The key as written in the BibTeX file, without surrounding space.
    """
    return key.replace("\\_", "_").strip()


def _cite_rebuild(match: re.Match[str]) -> str:
    r"""Build a real ``\cite`` command from one escaped citation.

    Args:
        match: A match of ``ESCAPED_CITE_PATTERN``; group 1 holds the keys.

    Returns:
        The ``\cite{...}`` command with cleaned, comma-separated keys.
    """
    keys: list[str] = [_key_clean(key) for key in match.group(1).split(",")]
    return "\\cite{" + ",".join(key for key in keys if key) + "}"


def citations_repair(text: str) -> str:
    r"""Turn escaped citations back into ``\cite`` commands.

    Args:
        text: LaTeX as pandoc wrote it.

    Returns:
        The text with every escaped citation in prose replaced. Citations
        inside inline code or a verbatim block are examples and stay as they
        are. Text without escaped citations is returned unchanged.

    Example:
        >>> citations_repair(r"See \textbackslash cite\{searle1980,some\_key\}.")
        'See \\cite{searle1980,some_key}.'
        >>> citations_repair(r"Already fine \cite{searle1980}.")
        'Already fine \\cite{searle1980}.'
        >>> citations_repair(r"Write \texttt{\textbackslash cite\{key\}}.")
        'Write \\texttt{\\textbackslash cite\\{key\\}}.'
    """
    spans: list[Span] = codeSpans_find(text)

    def cite_replace(match: re.Match[str]) -> str:
        """Rebuild one citation unless it is a code example.

        Args:
            match: A match of ``ESCAPED_CITE_PATTERN``.

        Returns:
            The real citation command, or the matched text unchanged when it
            lies inside code.
        """
        if _position_checkIsCode(match.start(), spans):
            return match.group(0)
        return _cite_rebuild(match)

    return ESCAPED_CITE_PATTERN.sub(cite_replace, text)


def citeKeys_extract(text: str) -> list[str]:
    r"""List the keys a LaTeX text cites.

    Args:
        text: LaTeX with real ``\cite`` commands.

    Returns:
        The keys cited in prose, sorted, each once. Citations inside inline
        code or a verbatim block are not counted. Empty if nothing is cited.

    Example:
        >>> citeKeys_extract(r"\cite{b,a} and \cite{a} but not \texttt{\cite{c}}")
        ['a', 'b']
    """
    spans: list[Span] = codeSpans_find(text)
    keys: set[str] = set()
    for match in CITE_PATTERN.finditer(text):
        if _position_checkIsCode(match.start(), spans):
            continue
        keys.update(key.strip() for key in match.group(1).split(",") if key.strip())
    return sorted(keys)


def bibKeys_parse(text: str) -> set[str]:
    r"""List the keys a BibTeX text defines.

    Args:
        text: Contents of one BibTeX file.

    Returns:
        The entry keys. ``@comment``, ``@string`` and ``@preamble`` blocks are
        not entries and are left out.

    Example:
        >>> sorted(bibKeys_parse("@article{searle1980,\n title={x}}\n@string{a = b,}"))
        ['searle1980']
    """
    return {
        match.group(2)
        for match in BIB_ENTRY_PATTERN.finditer(text)
        if match.group(1).lower() not in BIB_NON_ENTRIES
    }


def keysMissing_find(citeKeys: list[str], bibKeys: set[str]) -> list[str]:
    """Find cited keys that no BibTeX file defines.

    Args:
        citeKeys: Keys the document cites.
        bibKeys: Keys the BibTeX files define.

    Returns:
        The undefined keys, sorted. Empty when every citation resolves.

    Example:
        >>> keysMissing_find(["a", "b"], {"a"})
        ['b']
    """
    return sorted(set(citeKeys) - bibKeys)


def bibliography_insert(text: str, bibNames: list[str], style: str) -> str:
    r"""Add the bibliography commands before the end of the document.

    Args:
        text: A complete LaTeX document.
        bibNames: BibTeX file names without the ``.bib`` extension.
        style: BibTeX bibliography style.

    Returns:
        The text with ``\bibliographystyle`` and ``\bibliography`` placed
        before ``\end{document}``. Returned unchanged if there are no BibTeX
        files, if the text already has a bibliography, or if it has no
        document end to place one before.

    Example:
        >>> print(bibliography_insert("x\n\\end{document}\n", ["references"], "plain"))
        x
        \bibliographystyle{plain}
        \bibliography{references}
        \end{document}
        <BLANKLINE>
    """
    if not bibNames or "\\bibliography{" in text or DOCUMENT_END not in text:
        return text
    commands: str = f"\\bibliographystyle{{{style}}}\n\\bibliography{{{','.join(bibNames)}}}\n"
    head, _, tail = text.rpartition(DOCUMENT_END)
    return head + commands + DOCUMENT_END + tail


def latex_process(text: str, bibKeys: set[str], bibNames: list[str], style: str) -> Outcome:
    r"""Repair citations, attach the bibliography and report undefined keys.

    The bibliography is attached only when the document cites something, since
    BibTeX fails on a document without citations.

    Args:
        text: LaTeX as pandoc wrote it.
        bibKeys: Keys the BibTeX files define.
        bibNames: BibTeX file names without the ``.bib`` extension.
        style: BibTeX bibliography style.

    Returns:
        The repaired text with its cited and undefined keys.

    Example:
        >>> source = "\\textbackslash cite\\{a,b\\}\n\\end{document}\n"
        >>> outcome = latex_process(source, {"a"}, ["references"], "plain")
        >>> outcome.citeKeys, outcome.missingKeys
        (['a', 'b'], ['b'])
        >>> "\\bibliography{references}" in outcome.text
        True
    """
    repaired: str = citations_repair(text)
    citeKeys: list[str] = citeKeys_extract(repaired)
    if citeKeys:
        repaired = bibliography_insert(repaired, bibNames, style)
    return Outcome(
        text=repaired, citeKeys=citeKeys, missingKeys=keysMissing_find(citeKeys, bibKeys)
    )


def options_parse(arguments: list[str]) -> Options:
    """Parse the command line.

    Args:
        arguments: Command-line arguments, without the program name.

    Returns:
        The parsed options.

    Example:
        >>> options_parse(["a.tex", "refs.bib"]).bibPaths
        [PosixPath('refs.bib')]
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument("tex", type=Path, help="LaTeX file to repair in place")
    parser.add_argument("bib", nargs="*", type=Path, help="BibTeX files to cite from")
    parser.add_argument("--style", default=BIBLIOGRAPHY_STYLE, help="BibTeX bibliography style")
    parsed: argparse.Namespace = parser.parse_args(arguments)
    return Options(texPath=parsed.tex, bibPaths=parsed.bib, style=parsed.style)


def main() -> int:
    """Repair the LaTeX file named on the command line.

    Returns:
        ``EXIT_CLEAN`` always. Undefined keys are reported on standard error
        as warnings and do not fail the build.

    Example:
        >>> sys.argv = ["cites_fix.py", "build/tex/a.tex"]  # doctest: +SKIP
        >>> main()  # doctest: +SKIP
        0
    """
    options: Options = options_parse(sys.argv[1:])
    bibKeys: set[str] = set()
    for bibPath in options.bibPaths:
        bibKeys |= bibKeys_parse(bibPath.read_text(encoding="utf-8"))
    outcome: Outcome = latex_process(
        options.texPath.read_text(encoding="utf-8"),
        bibKeys,
        [bibPath.stem for bibPath in options.bibPaths],
        options.style,
    )
    options.texPath.write_text(outcome.text, encoding="utf-8")
    for key in outcome.missingKeys:
        print(
            f"warning: {options.texPath}: citation key not in bibliography: {key}", file=sys.stderr
        )
    return EXIT_CLEAN


if __name__ == "__main__":
    raise SystemExit(main())
