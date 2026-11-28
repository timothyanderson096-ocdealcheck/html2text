import pytest

from html2text import HTML2Text


def test_failed_wrap_preserves_inline_links():
    converter = HTML2Text(bodywidth=-1)
    converter.wrap_links = False
    converter.inline_links = True
    with pytest.raises(ValueError):
        converter.handle("This paragraph needs wrapping.")

    converter.body_width = 72
    assert converter.handle('<a href="/doc">document</a>') == "[document](/doc)\n\n"
