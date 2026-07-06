import pytest

from pages.Portfolio import Portfolio


@pytest.mark.smoke
def test_Portfolio(page):
    a1 = Portfolio(page)
    a1.Portfolio_click()