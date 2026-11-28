import html2text


def test_indentation_before_first_emphasized_link():
    html = '<b>\n  <a href="/a">one</a></b>'
    assert html2text.html2text(html) == "**[one](/a)**\n\n"


def test_adjacent_link_after_image_only_link_inside_emphasis():
    html = '<b>Open <a href="/a"><img src="/i" alt="i"></a><a href="/b">B</a></b>'
    assert html2text.html2text(html) == "**Open [![i](/i)](/a)[B](/b)**\n\n"
