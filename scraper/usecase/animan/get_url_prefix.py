import re


def get_url_prefix(url: str) -> str:
    """
    例: https://animanch.com/archives/21035595.html
    → '21035595' の先頭 5 文字 (21035) を返す
    取得できない場合は '00000' を返す
    """
    match = re.search(r"/archives/(\d+)", url)
    if match:
        return match.group(1)[:5]  # 先頭5文字
    return "00000"
