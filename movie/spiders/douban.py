import scrapy

from movie.items import MovieItem
from movie.parsers import parse_douban_top250


class DoubanSpider(scrapy.Spider):
    """豆瓣电影 Top250。"""

    name = "douban"
    allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/top250"]

    def parse(self, response):
        movies = parse_douban_top250(response.text)
        self.logger.info("douban: 本页解析到 %d 部电影", len(movies))
        for meta in movies:
            yield MovieItem(source="douban", **meta)
        next_url = response.css(".paginator .next a::attr(href)").get()
        if next_url:
            yield response.follow(next_url, callback=self.parse)
