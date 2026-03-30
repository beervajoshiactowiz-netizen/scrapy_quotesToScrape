import scrapy
from lxml import html
from ..items import QuotesItem

class QuoteSpider(scrapy.Spider):
    name="quotes"
    start_urls=[
        "https://quotes.toscrape.com/"
    ]

    def parse(self, response):
        items=QuotesItem()
        tree=html.fromstring(response.body)
        text=tree.xpath('//div[@class="quote"]')
        for quote in text:

            quote_text = quote.xpath('string(.//span[@class="text"])')
            author= quote.xpath('string(.//span//small[@class="author"])')
            tag= quote.xpath('string(.//div[@class="tags"]//meta/@content)')
            items['quote']=quote_text
            items['author']=author
            items['tag']=tag
            yield items
        next_page=tree.xpath('string(//li[@class="next"]//a/@href)')
        if next_page is not None:
            yield response.follow(next_page,callback=self.parse)

