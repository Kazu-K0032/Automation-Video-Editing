"""YouTubeの動画IDを取得する."""

import re
from typing import Optional


def get_youtube_id(url: str) -> Optional[str]:
    """Youtubeの動画IDを取得する.

    https://www.youtube.com/embed/P4jTLEnAUEs?rel=0
    -> P4jTLEnAUEs

    Args:
        url (str): YouTubeのURL.

    Returns:
        str: 動画ID.
    """
    # 相対パスの場合、https:を追加
    if url.startswith("//"):
        url = f"https:{url}"

    # 動画IDを抽出
    patterns = [
        r"(?:embed/|v=|/)([a-zA-Z0-9_-]{11})",  # 標準的な形式
        r"youtu\.be/([a-zA-Z0-9_-]{11})",  # 短縮URL
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return ""


if __name__ == "__main__":
    # python -m scraper.usecase.youtube.get_youtube_id
    test_url = "https://www.youtube.com/embed/P4jTLEnAUEs?rel=0"
    result = get_youtube_id(test_url)
    print(result)
