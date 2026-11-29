# movie

影视垂直爬虫（Scrapy 2.x）。由原 `douban`（2016 年，Scrapy 1.4 + Python 2）重写而来，
用于以后抓取影视站点，站内结构变化只需改 `movie/parsers.py`。

- 默认 spider：`douban`（豆瓣电影 Top250）；
- 结果写入 `./data/<spider>.jsonl`（可用 `MOVIE_OUT_DIR` 改目录）；
- 原 `douban` 仓库里的图书部分已独立到 [book](https://github.com/arachno-spider/book)，
  旧代码保留在 git 历史中。

## 安装

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## 运行

```bash
scrapy crawl douban      # 豆瓣电影 Top250
scrapy list              # 查看已注册 spider
```

## 数据字段

`MovieItem`（`movie/items.py`）：`source, title, url, rating, quote, info, rank, cover`。

## 新增一个影视站点

1. `movie/parsers.py` 加 `parse_<site>_list(html)`（纯函数）；
2. `movie/spiders/<site>.py` 写 spider，`yield MovieItem(source="<site>", ...)`；
3. `tests/test_parsers.py` 用页面 fixture 补单测。

## 现状说明

- 豆瓣有反爬（频率限制/登录），已把并发压到 4、延迟 2s；
- 只抓 Top250 列表；如需详情/短评，在 spider 里追加 `response.follow`。

## 测试与 CI

```bash
pytest -q     # 解析层 + pipeline
scrapy list   # 校验 spider 能加载
```

CI：`.github/workflows/ci.yml`（Python 3.11/3.12）。
