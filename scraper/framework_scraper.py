"""【フレームワーク層】スクレイピング処理."""

from scraper.infrastructure.http_client import HttpClient
from scraper.infrastructure.image_downloader import ImageDownloader
from scraper.infrastructure.json_repository import JsonRepository
from scraper.interface_adapter.animan_parser import parse_comments, parseTitle
from scraper.usecase.animan.get_url_prefix import get_url_prefix
from setup.config import Config
from setup.logging import setup_logging


def framework_scraper():
    """スクレイピング処理."""
    # ロギングの設定
    setup_logging()

    # HTMLの取得
    http_client = HttpClient()
    html = http_client.get_html(Config.SCRAPING_TARGET_URL)

    # タイトルの取得
    title = parseTitle(html)
    print(f"タイトル: {title}")

    # コメントの取得とJSONファイルの保存
    json_file_name = get_url_prefix(Config.SCRAPING_TARGET_URL)
    image_downloader = ImageDownloader(
        Config.SCRAPING_OUTPUT_DIR + Config.SCRAPING_IMAGE_RELATIVE_DIR
    )
    print(f"ファイル名: {json_file_name}")

    json_repository = JsonRepository(Config.SCRAPING_OUTPUT_DIR)
    for is_sub in [False, True]:
        comments = parse_comments(
            html, is_sub=is_sub, image_downloader=image_downloader
        )
        print(f"{'サブ' if is_sub else 'メイン'}コメント数: {len(comments)}")
        json_repository.save_comments(
            file_name=json_file_name,
            title=title,
            url=Config.SCRAPING_TARGET_URL,
            comments=comments,
            is_sub=is_sub,
        )


if __name__ == "__main__":
    """
    テスト用のあにまんURL
    1. 通常スレッド(画像タグのパターンが2つ)
    - https://animanch.com/archives/21035595.html
    2. Twitterリンクのあるスレッド
    - https://animanch.com/archives/20888676.html
    3. Twitterの動画のあるスレッド
    - https://animanch.com/archives/21080308.html
    4. Youtubeの動画のあるスレッド
    - https://animanch.com/archives/21070193.html
    """
    # source .venv/bin/activate
    # pre-commit run --all-files
    # python -m scraper.framework_scraper
    framework_scraper()
