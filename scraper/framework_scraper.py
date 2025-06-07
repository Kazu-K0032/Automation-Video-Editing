# スクレイピング処理

from scraper.infrastructure.http_client import HttpClient
from scraper.infrastructure.json_repository import JsonRepository
from scraper.interface_adapter.animan_parser import parseComments, parseTitle
from scraper.usecase.animan.get_url_prefix import get_url_prefix
from setup.config import Config


def framework_scraper():
    # HTMLの取得
    http_client = HttpClient()
    html = http_client.getHTML(Config.SCRAPING_TARGET_URL)

    # タイトルの取得
    title = parseTitle(html)
    print(f"タイトル: {title}")

    # コメントの取得とJSONファイルの保存
    json_file_name = get_url_prefix(Config.SCRAPING_TARGET_URL)
    json_repository = JsonRepository(Config.SCRAPING_OUTPUT_DIR)
    for is_sub in [False, True]:
        comments = parseComments(html, is_sub=is_sub)
        print(f"{'サブ' if is_sub else 'メイン'}コメント数: {len(comments)}")
        json_repository.save_comments(
            file_name=json_file_name,
            title=title,
            url=Config.SCRAPING_TARGET_URL,
            comments=comments,
            is_sub=is_sub,
        )


if __name__ == "__main__":
    # source .venv/bin/activate
    # python -m scraper.framework_scraper
    framework_scraper()
