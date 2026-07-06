class vertical:
    def __init__(self,page):
        self.page = page
        self.vertical = page.locator("(//a[text()='Verticals'])[1]")

        self.Trading=page.locator("//strong[text()='Trading']")
        self.Retails=page.locator("//strong[text()='Retail and Ecommerce']")
        self.Healthcare=page.locator("//strong[text()='Healthcare']")
        self.Fintech=page.locator("//strong[text()='Fintech']")
        self.custom_App=page.locator("//strong[text()='Custom App']")

        #Trading
        self.ST=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
        self.AT=page.locator("//a[text()='Algo Trading']")
        self.PT=page.locator("//a[text()='Paper Trading']")
        self.CT=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.CFDT=page.locator("(//a[text()='CFD Trading'])[1]")
        self.WPT=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
        self.TAD=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')

        # Reatil and Ecommerce
        self.ecomW=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[1]')
        self.ecomA=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
    

        #Healthcare
        self.diet=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.HTA=page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')


        #Fintech
        self.posSD=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.crypto=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
    

        #Custom App
        self.desktop_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.crm=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
        self.hrm=page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.erp=page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        self.travel=page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
        self.elearn=page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
        self.dating=page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        self.realestate=page.locator('(//a[@href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"])[1]')
        self.crmDevUsa=page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
    


    # def mousehover(self):
    #     list = [self.Trading,self.Retails,self.Healthcare,self.Fintech,self.custom_App]
    #     for i in list:
    #         self.vertical.hover()
    #         i.hover()
    #         self.page.wait_for_timeout(2000)


    def trading(self):
        Trad_list = [self.ST,self.AT,self.PT,self.CT,self.CFDT,self.WPT,self.TAD]
        for a in Trad_list:
          self.vertical.hover()
          self.Trading.hover()
          a.click()
          #self.page.wait_for_timeout(2000)
          self.page.wait_for_load_state(state="load")

    def retails(self):
        retails_list=[self.ecomW, self.ecomA]
        for b in retails_list:
            self.vertical.hover()
            self.Retails.hover()
            b.click()
            self.page.wait_for_timeout(1000)
            self.page.go_back()

    def health(self):
        health_list=[self.diet,self.HTA]
        for c in health_list:
           self.vertical.hover()
           self.Healthcare.hover()
           c.click()
           #self.page.wait_for_timeout(2000)
           self.page.wait_for_load_state(state="load")

    def fintech(self): 
        fintech_list=[self.posSD,self.crypto]
        for d in fintech_list:
           self.vertical.hover()
           self.Fintech.hover()
           d.click()
           #self.page.wait_for_timeout(2000)
           self.page.wait_for_load_state(state="load")


    def customApp(self):
        customApp_list=[self.desktop_dev,self.crm,self.hrm,self.erp,self.travel,self.elearn,self.dating,self.realestate,self.crmDevUsa]
        for e in customApp_list:
           self.vertical.hover()
           self.custom_App.hover()
           e.click()
           #self.page.wait_for_timeout(2000)
           self.page.wait_for_load_state(state="load")



