"""URLからプレフィックスを取得するモジュール.

このモジュールはURLから特定のパターンを抽出し、プレフィックスを生成します。
"""

import re


def get_url_prefix(url: str) -> str:
    """URLからプレフィックスを取得する.

    例: https://animanch.com/archives/21035595.html
    → '21035' を返す
    取得できない場合は '00000' を返す

    Args:
        url (str): 対象のURL

    Returns:
        str: 抽出したプレフィックス
    """
    match = re.search(r"/archives/(\d+)", url)
    if match:
        return match.group(1)[:5]  # 先頭5文字
    return "00000"


def get_image_url_prefix(url: str) -> str:
    """画像URLからプレフィックスを取得する.

    例: https://bbs.animanch.com/arc/img/4285528/12
    → '428552812' を返す
    取得できない場合は '000000000' を返す

    Args:
        url (str): 画像のURL

    Returns:
        str: 画像URLから抽出したプレフィックス
    """
    match = re.search(r"/arc/img/(\d+)/(\d+)", url)
    if match:
        return f"{match.group(1)}{match.group(2)}"
    return "000000000"


if __name__ == "__main__":
    # python -m scraper.usecase.animan.get_url_prefix
    print(get_image_url_prefix("https://bbs.animanch.com/arc/img/4285528/12"))
