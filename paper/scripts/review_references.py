"""Render the article-only bibliography for an offline review copy without biblatex/biber."""
from pathlib import Path
import re

PAPER = Path(__file__).resolve().parents[1]


def joined(names):
    if len(names) > 2:
        return ", ".join(names[:-1]) + ", and " + names[-1]
    return " and ".join(names)


def generate():
    text = (PAPER / "references.bib").read_text()
    entries = {}
    for key, body in re.findall(r"@article\{(\w+),\n(.*?)\n\}", text, re.S):
        fields = dict(re.findall(r"^\s*(\w+) = \{(.*)\},?$", body, re.M))
        byline = fields["author"].split(" and ")
        surnames = [n.rsplit(" ", 1)[1] for n in byline]
        authors = [surnames[0] + ", " + byline[0].rsplit(" ", 1)[0], *byline[1:]]
        short = joined(surnames) if len(authors) <= 3 else surnames[0] + " et~al."
        year, title = fields["year"], fields["title"]
        issue = " (" + fields["number"] + ")" if "number" in fields else ""
        pages = fields["pages"]
        if "--" in pages:
            pages = pages.replace("--", "--\\allowbreak{}")
        url = r" \url{https://doi.org/" + fields["doi"] + "}." if fields.get("doi") else ""
        item = (r"\bibitem[" + short + "(" + year + ")]{" + key + "}\n" + joined(authors)
                + ". " + year + ". " + chr(96)*2 + title + ".'' " + r"\emph{" + fields["journal"] + "} "
                + fields["volume"] + issue + ": " + pages + "." + url)
        entries[(authors[0].lower(), year, key)] = item
    if len(entries) != len(re.findall(r"^@", text, re.M)):
        raise ValueError("Check the author-date review bibliography format for new entries")
    return "\n\n".join([r"\begin{thebibliography}{99}", *(entries[k] for k in sorted(entries)),
                         r"\end{thebibliography}"]) + "\n"


if __name__ == "__main__":
    (PAPER / "tables" / "review_references.tex").write_text(generate())
