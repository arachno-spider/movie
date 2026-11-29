"""Spider 级测试：列表解析、翻页、首页 0 条保护。"""

import pytest
from scrapy.exceptions import CloseSpider
from scrapy.http import HtmlResponse, Request
from test_parsers import TOP250_HTML

from movie.items import MovieItem
from movie.spiders.douban import DoubanSpider


def make_response(url: str, body: str, status: int = 200) -> HtmlResponse:
    return HtmlResponse(
        url=url,
        body=body.encode("utf-8"),
        encoding="utf-8",
        status=status,
        request=Request(url),
    )


def test_parse_yields_movies():
    spider = DoubanSpider()
    out = list(spider.parse(make_response("https://movie.douban.com/top250", TOP250_HTML)))

    assert len(out) == 2
    assert all(isinstance(item, MovieItem) for item in out)
    assert out[0]["year"] == "1994"
    assert out[0]["country"] == "美国"


def test_parse_follows_next_page():
    spider = DoubanSpider()
    html = TOP250_HTML + '<div class="paginator"><span class="next"><a href="?start=25">后页</a></span></div>'
    out = list(spider.parse(make_response("https://movie.douban.com/top250", html)))

    requests = [item for item in out if isinstance(item, Request)]
    assert len(requests) == 1
    assert "start=25" in requests[0].url
    assert requests[0].meta["page"] == 2


def test_empty_first_page_closes():
    spider = DoubanSpider()
    with pytest.raises(CloseSpider):
        list(spider.parse(make_response("https://movie.douban.com/top250", "<html></html>")))


def test_blocked_page_closes():
    spider = DoubanSpider()
    with pytest.raises(CloseSpider):
        list(spider.parse(make_response("https://movie.douban.com/top250", "", status=403)))
