import pytest

from html2text import HTML2Text


@pytest.mark.parametrize("suffix", ["'s owner", "’s owner"])
def test_possessive_after_alt_stays_attached(suffix):
    converter = HTML2Text(bodywidth=0)
    converter.images_to_alt = True
    html = '<img alt="Ada" src="portrait.png">' + suffix
    assert converter.handle(html).strip() == "Ada" + suffix
