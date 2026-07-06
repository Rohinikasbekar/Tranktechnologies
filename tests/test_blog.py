import pytest

from pages.blog import Blog

@pytest.mark.smoke
def test_blog(page):
    b1 = Blog(page)
    b1.blog_click()