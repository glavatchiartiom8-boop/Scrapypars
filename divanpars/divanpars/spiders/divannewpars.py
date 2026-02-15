import scrapy
import csv
import requests

class DivannewparsSpider(scrapy.Spider):
    name = "divannewpars"
    allowed_domains = ["https://divan.ru"]
    start_urls = ["https://www.divan.ru/cheboksary/category/tovary-dlya-zhivotnyh?sort=0"]

    parsed_data = []
    def parse(self, response):
        lightnings = response.css('div.ProductCardMain_card__KQzzn')
        for lightning in lightnings:
            yield {
                'name' : lightning.css('div.Name_name__Wqn5R::text').get(),
                'price' : lightning.css('span.ui-LD-ZU::text').get(),
                'url' : lightning.css('a::attr(href)').get(),
                'image' : lightning.css('img::attr(src)').get(),
            }