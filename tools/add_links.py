"""Link the studies and the quiz from the built front page: python tools/add_links.py site

aimpg builds the front page and knows only the scoreboard and Report No. 1. These pages live in this repo, so the links are
added here. If the front page changes shape and the place is not found, the page is left as it is.
"""

import sys
from pathlib import Path

LINKS = (
    ("open-door", "Will they take your pull request?", "What happened to outside pull requests in 484 open-source projects. Look yours up."),
    ("admit", "Admit you used AI. Does your code get rejected more?", "Guess the number first, then see what happened in 39 open-source projects."),
    ("asked", "\u201cDid you use AI?\u201d", "What people answered when open-source projects asked, and what their commits said."),
    ("your-2026", "Your 2026 with AI", "Type your GitHub name. How much of your year says AI helped?"),
    ("linux-label", "Linux dropped its AI label. Then AI \u201cdisappeared.\u201d", "Commits saying AI helped went from 18% to 5% in two months."),
    ("ai-labels", "Do AI-labelled commits last?", "60 open-source projects: about as long as the rest."),
    ("ai-or-never", "AI or Never?", "A one-minute daily quiz: which famous projects say AI helped, and which never did?"),
)


def main(site: str) -> int:
    page = Path(site) / "index.html"
    text = page.read_text()
    start = text.find('<a href="report-1/">')
    end = text.find("</p>", start)
    if start < 0 or end < 0:
        print("front page: no place found for the links, left as it is")
        return 0
    items = "".join(f'<li><a href="{path}/">{name}</a> {what}</li>' for path, name, what in LINKS if (Path(site) / path / "index.html").is_file())
    page.write_text(f"{text[:end + 4]}<p><b>Look-ups and studies</b></p><ul>{items}</ul>{text[end + 4:]}")
    print(f"front page: {items.count('<li>')} links added")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
