import pytest

from pages.about_us import About_Us


@pytest.mark.smoke
def test_aboutUs(page):
    a1 = About_Us(page)
    a1.Aboutus()