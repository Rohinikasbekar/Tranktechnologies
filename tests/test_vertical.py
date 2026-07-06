
import pytest

from pages.vertical import vertical

@pytest.mark.smoke
def test_vertical(page):
    v1 = vertical(page)
    #v1.mousehover()
    v1.trading()
    v1.retails()
    v1.health()
    v1.fintech()
    v1.customApp()
    