class About_Us:
    def __init__(self,page):
        self.page = page
        self.About = page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]')
       

    def Aboutus(self):
        self.About.click()
        #self.page.wait_for_timeout(2000)
        self.page.wait_for_load_state(state="load")
        #self.page.go_back()