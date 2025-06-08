"""URLからプレフィックスを取得するモジュール.

このモジュールはURLから特定のパターンを抽出し、プレフィックスを生成する.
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
