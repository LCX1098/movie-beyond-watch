import scrapy
from scrpy.mov.mov.items import  MovItem
class MovvSpider(scrapy.Spider):
    name = "movv"
    #allowed_domains = ["ssr1.scrape.center"]
    start_urls = ["https://ssr1.scrape.center"]

    def parse(self, response):
        movv=MovItem()
        
        for item in response.xpath('//div[@class="el-card item m-t is-hover-shadow"]'):
            movv=MovItem()
            movv["title"] = item.xpath('.//h2[contains(@class, "m-b-sm")]/text()').get()
            movv["rating"] = item.xpath('.//p[contains(@class, "score m-t-md m-b-n-sm")]/text()').get()
            
            yield movv
        next_page = response.xpath('//a[contains(@class, "next")]/@href').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)    