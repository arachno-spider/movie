import scrapy
from scrapy.exceptions import CloseSpider

from movie.items import MovieItem
from movie.parsers import parse_douban_top250


class DoubanSpider(scrapy.Spider):
    """豆瓣电影 Top250。"""

    name = "douban"
    allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/top250"]
    handle_httpstatus_list = [403, 404]

    def parse(self, response):
        if response.status in (403, 404):
            raise CloseSpider(f"豆瓣电影列表页被拦截或不存在：HTTP {response.status}")

        movies = parse_douban_top250(response.text)
        self.logger.info("douban: 本页解析到 %d 部电影", len(movies))
        if not movies and response.meta.get("page", 1) == 1:
            raise CloseSpider("豆瓣电影首页未解析到数据，可能被登录/风控拦截或选择器已失效")

        for meta in movies:
            yield MovieItem(source="douban", **meta)

        next_url = response.css(".paginator .next a::attr(href)").get()
        if next_url:
            yield response.follow(
                next_url,
                callback=self.parse,
                meta={"page": response.meta.get("page", 1) + 1},
            )
