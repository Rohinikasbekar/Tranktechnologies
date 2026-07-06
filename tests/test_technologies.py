import pytest

from pages.technologies import technologies

@pytest.mark.smoke
def test_technologies(page):
    t1 = technologies(page)
   # t1.technology()
    t1.ecommerce_hover()
    t1.mobileApp_hover()
    
    