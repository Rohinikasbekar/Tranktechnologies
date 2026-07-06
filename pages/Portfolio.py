class Portfolio:
    def __init__(self,page):
        self.page = page
        self.Portfolio = page.locator('(//a[@href="https://www.tranktechnologies.com/portfolio"])[1]')

    def Portfolio_click(self):
        self.Portfolio.click()
        #self.page.wait_for_timeout(2000)
        self.page.wait_for_load_state(state="load")