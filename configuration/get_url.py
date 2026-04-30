from configuration.get_browser import OpenBrowser


class OpenUrl:
    def open_url(self):
        obj = OpenBrowser()
        driver = obj.chrome()
        driver.get("https://powercrm.crm8.dynamics.com/main.aspx?appid=2a332e27-b9e3-ef11-be21-000d3af29543&pagetype=entitylist&etn=df_lead&viewid=0761717c-ef68-ef11-a670-000d3af2157d&viewType=1039")
        return driver


obj = OpenUrl()
obj.open_url()