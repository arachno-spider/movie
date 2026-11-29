"""解析层单测：fixture 按豆瓣电影 Top250 页面结构编写。"""

from movie.parsers import parse_douban_top250

TOP250_HTML = """
<ol class="grid_view">
  <li>
    <div class="item">
      <div class="pic">
        <em>1</em>
        <a href="https://movie.douban.com/subject/1292052/"><img src="a.jpg" /></a>
      </div>
      <div class="info">
        <div class="hd">
          <a href="https://movie.douban.com/subject/1292052/">
            <span class="title">肖申克的救赎</span>
            <span class="other">/ The Shawshank Redemption</span>
          </a>
        </div>
        <div class="bd">
          <p>1994 / 美国 / 犯罪 剧情</p>
          <div class="star"><span class="rating_num">9.7</span></div>
          <p class="quote"><span class="inq">希望让人自由。</span></p>
        </div>
      </div>
    </div>
  </li>
  <li>
    <div class="item">
      <div class="pic"><em>2</em><a href="/subject/1291546/"><img src="b.jpg" /></a></div>
      <div class="info">
        <div class="hd"><a href="/subject/1291546/"><span class="title">霸王别姬</span></a></div>
        <div class="bd">
          <p>1993 / 中国大陆 / 剧情 爱情</p>
          <div class="star"><span class="rating_num">9.6</span></div>
          <p class="quote"><span class="inq">风华绝代。</span></p>
        </div>
      </div>
    </div>
  </li>
</ol>
"""


def test_parse_douban_top250():
    movies = parse_douban_top250(TOP250_HTML, base="https://movie.douban.com")
    assert len(movies) == 2
    assert movies[0] == {
        "title": "肖申克的救赎",
        "url": "https://movie.douban.com/subject/1292052/",
        "rating": "9.7",
        "quote": "希望让人自由。",
        "info": "1994 / 美国 / 犯罪 剧情",
        "year": "1994",
        "country": "美国",
        "genres": "犯罪 剧情",
        "rank": "1",
        "cover": "a.jpg",
    }
    assert movies[1]["url"] == "https://movie.douban.com/subject/1291546/"
    assert movies[1]["rank"] == "2"


def test_parse_douban_top250_empty():
    assert parse_douban_top250("<html></html>") == []
