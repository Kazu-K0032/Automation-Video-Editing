"""URLの検証を行うモジュール.

このモジュールはURLの形式が正しいかどうかを検証する.
"""

import re


def is_valid_url(url: str) -> bool:
    """URLが有効かどうかを検証する.

    Args:
        url (str): 検証対象のURL

    Returns:
        bool: URLが有効な場合はTrue、そうでない場合はFalse
    """
    # URLの正規表現パターン
    url_pattern = re.compile(
        r"^(https?://)"  # スキーム (http または https)
        r"([a-zA-Z0-9.-]+)"  # ドメイン名
        r"(:[0-9]{1,5})?"  # ポート番号 (オプション)
        r"(/.*)?$"  # パス部分 (オプション)
    )

    return bool(url_pattern.match(url))


if __name__ == "__main__":
    image_url = "https://example.com/image.png"
    print(is_valid_url(image_url))  # True

    invalid_url = "//img.animanch.com/2024/12/1-382.jpg"
    print(is_valid_url(invalid_url))  # False
