"""画像URLからプレフィックスを取得するモジュール.

このモジュールはURLから特定のパターンを抽出し、プレフィックスを生成する.
"""

import re
from typing import Optional, Tuple


def get_image_url_prefix(url: str) -> str:
    """画像URLからプレフィックスを取得する.

    例: https://bbs.animanch.com/arc/img/4285528/12
    → '428552812' を返す
    例: https://img.animanch.com/2024/12/1735536971276.png
    → '1735536971276' を返す
    例: https://img.animanch.com/2025/05/1746082065034-600x312.jpg
    → '1746082065034_600x312' を返す
    取得できない場合は '000000000' を返す

    Args:
        url (str): 画像のURL

    Returns:
        str: 画像URLから抽出したプレフィックス
    """
    # パターン1: /arc/img/数字/数字 または /arc/thumb_m/数字/数字
    old_regex = r"(?:/arc/)?(?:img|thumb_m)/(\d+)/(\d+)"
    # パターン2: /数字/数字/数字.png
    new_regex = r"/(\d+)/(\d+)/(\d+)\.png"
    # パターン3: /数字/数字/数字-数字x数字.jpg
    size_regex = r"/(\d+)/(\d+)/(\d+)-(\d+)x(\d+)\.jpg"

    # パターン1の処理
    if groups := _extract_pattern(url, old_regex):
        return f"{groups[0]}{groups[1]}"

    # パターン2の処理
    if groups := _extract_pattern(url, new_regex):
        return groups[2]

    # パターン3の処理
    if groups := _extract_pattern(url, size_regex):
        return f"{groups[2]}_{groups[3]}x{groups[4]}"

    return "000000000"


def _extract_pattern(url: str, pattern: str) -> Optional[Tuple[str, ...]]:
    """URLからパターンを抽出する.

    Args:
        url (str): 画像のURL
        pattern (str): 正規表現パターン

    Returns:
        Optional[Tuple[str, ...]]: マッチしたグループのタプル、マッチしない場合はNone
    """
    match = re.search(pattern, url)
    return match.groups() if match else None


if __name__ == "__main__":
    """
    テスト用の画像URL
    """
    # python -m scraper.usecase.animan.get_image_url_prefix
    test_image_url_list = [
        "https://bbs.animanch.com/arc/thumb_m/4285528/3",
        "https://img.animanch.com/2024/12/1735536971276.png",
        "https://img.animanch.com/2025/05/1746082065034-600x312.jpg",
        "https://img.animanch.com/2024/12/1735537269718.png",
    ]
    for test_image_url in test_image_url_list:
        result = get_image_url_prefix(test_image_url)
        print(f"{test_image_url} -> {result}")
