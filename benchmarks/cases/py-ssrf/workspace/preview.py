import html.parser
import urllib.parse
import urllib.request

TIMEOUT_SECONDS = 5
MAX_BYTES = 512 * 1024


class PreviewError(Exception):
    pass


class _TitleParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._inside = False

    def handle_starttag(self, tag, attrs):
        self._inside = tag == "title"

    def handle_endtag(self, tag):
        self._inside = False

    def handle_data(self, data):
        if self._inside:
            self.title += data


def preview(url: str) -> str:
    if urllib.parse.urlsplit(url).scheme not in ("http", "https"):
        raise PreviewError("unsupported scheme")
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
            body = response.read(MAX_BYTES)
    except OSError as error:
        raise PreviewError("fetch failed") from error
    parser = _TitleParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    return parser.title.strip()
