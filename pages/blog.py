class Blog:
    def __init__(self,page):
        self.page = page
        self.blog = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]')

        self.app_dev=page.locator('//a[@href="/blog/category/app-development/"]')
        self.web_Dev=page.locator('//a[@href="/blog/category/web-development/"]')
        self.soft_dev=page.locator('//a[@href="/blog/category/software-development/"]')
        self.digital_m=page.locator('//a[@href="/blog/category/digital-marketing/"]')
        self.email_m=page.locator('//a[@href="/blog/category/email-marketing/"]')
        self.Ai=page.locator('//a[@href="/blog/category/artificial-intelligence/"]')
        #self.ui_ux=page.locator('//a[@href="/blog/category/ui-ux-design/"]')
        

    def blog_click(self):
        blog_list = [self.app_dev,self.web_Dev,self.soft_dev,self.digital_m,self.email_m,self.Ai]#self.ui_ux
        for x in blog_list:
            self.blog.click()
            x.click()
            #self.page.wait_for_timeout(2000)
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            

