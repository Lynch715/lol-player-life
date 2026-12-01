"""Install the purchase announcement in the GitHub Pages artifact."""
from html.parser import HTMLParser
from pathlib import Path
from sys import argv


class DocumentHead(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.end = None
        self.feed(source)

    def handle_endtag(self, tag):
        if tag == "head" and self.end is None:
            self.end = self.getpos()


def install(site, filename, script):
    path = site / filename
    source = path.read_bytes().decode("utf-8")
    marker = "<!-- DadadaGame player notice -->"
    if marker not in source:
        head = DocumentHead(source).end
        if head is None:
            raise ValueError(f"No closing head tag in {path}")
        line, column = head
        lines = source.splitlines(keepends=True)
        offset = sum(map(len, lines[:line - 1])) + column
        tag = f'{marker}\n<script defer src="./{script.name}"></script>\n'
        path.write_bytes((source[:offset] + tag + source[offset:]).encode("utf-8"))
    (path.parent / script.name).write_bytes(script.read_bytes())


if __name__ == "__main__":
    for entry in argv[2:]:
        install(Path(argv[1]), entry, Path(__file__).with_name("dadadagame-notice.js"))
