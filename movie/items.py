"""影视数据模型。"""

import scrapy


class MovieItem(scrapy.Item):
    source = scrapy.Field()  # douban
    title = scrapy.Field()
    url = scrapy.Field()
    rating = scrapy.Field()
    quote = scrapy.Field()
    info = scrapy.Field()  # 原始“年份 / 国家 / 类型”字符串
    year = scrapy.Field()
    country = scrapy.Field()
    genres = scrapy.Field()
    rank = scrapy.Field()
    cover = scrapy.Field()
