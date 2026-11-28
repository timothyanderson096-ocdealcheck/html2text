from html2text import HTML2Text


def test_picture_preserves_nonbreaking_space_in_source_url():
    filename = "spring\u00a0flowers.jpg"
    picture = f'<picture><source srcset="{filename} 1x"><img alt="Flowers"></picture>'
    direct = f'<img src="{filename}" alt="Flowers">'
    assert HTML2Text(bodywidth=0).handle(picture) == HTML2Text(bodywidth=0).handle(
        direct
    )
