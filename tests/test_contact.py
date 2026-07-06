import pytest

from pages.contact import Contact_us

@pytest.mark.smoke
def test_contact(page):
    c1 = Contact_us(page)
    c1.contactUsFill()
    c1.Social_media_footer()
    #c1.Ecommerce_arrow()