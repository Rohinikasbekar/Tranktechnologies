class Contact_us:
    def __init__(self,page):
        self.page = page
        self.contact = page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')

        self.name=page.locator('(//input[@placeholder="Your Name"])[2]')
        self.mail=page.locator('(//input[@placeholder="Your Mail"])[2]')
        self.company=page.locator('(//input[@placeholder="Your Company"])[2]')
        self.serviceDropDown=page.locator('(//select[@name="service"])[2]')
        self.phone=page.locator('(//input[@name="phone"])[2]')
        self.message=page.locator('(//textarea[@placeholder="Message"])[2]')

        # Social media Footer

        #Web development
        self.CMSWD=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.CWDP=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')

         #UI UX Design
        self.MADC=page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
        self.RWDC=page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.BIDSC=page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')

        # APP Development
        self.IOSMAD=page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.HMAD=page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.CPMAD=page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
        self.PWAD=page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')

        #Graphic Design
        self.LDC=page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.BDC=page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.PDC=page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.BCDC=page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')

        # self.Ecommerce_arrow = page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]')
        # self.arrow1 = page.locator('//a[@href="https://www.tranktechnologies.com/website-development-company"]')
    
        
    def contactUsFill(self):
        self.contact.click()
        self.name.fill("Rohini")
        self.mail.fill('rskasbekar12@gmail.com')
        self.company.fill('indexnine')
        self.serviceDropDown.select_option("App Development")
        self.phone.fill('1234567890')
        self.message.fill(" Rohini Kasbekar")
        #self.page.wait_for_timeout(2000)
        self.page.wait_for_load_state(state="load")

    
    def Social_media_footer(self):
        social_list=[self.CMSWD,self.CWDP,self.MADC,self.RWDC,self.BIDSC,self.IOSMAD,self.HMAD,self.CPMAD,self.PWAD,self.LDC,self.BDC,self.PDC,self.BCDC]
        for h in social_list:
            h.click()
            #self.page.wait_for_timeout(2000)
            self.page.wait_for_load_state(state="load")
            self.page.go_back()

    # def Ecommerce_arrow(self):
    #     self.Ecommerce_arrow.click()
    #     self.page.wait_for_timeout(2000)
    #     self.arrow1.click()
    #     self.page.wait_for_timeout(2000)

   