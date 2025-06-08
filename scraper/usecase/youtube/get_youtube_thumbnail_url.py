"""YouTubeのサムネイルURLを取得する."""


def get_youtube_thumbnail_url(youtube_id: str) -> str:
    """YouTubeのサムネイルURLを取得する.

    Args:
        youtube_id (str): YouTubeの動画ID.

    Returns:
        str: YouTubeのサムネイルURL.
    """
    youtube_url_first = "https://img.youtube.com/vi/"
    youtube_url_second = "/0.jpg"
    return f"{youtube_url_first}{youtube_id}{youtube_url_second}"


if __name__ == "__main__":
    """
    YoutubeのサムネイルURLの取得テスト
    - https://img.youtube.com/vi/P4jTLEnAUEs/0.jpg
    - https://www.youtube.com/watch?v=QajmrUjqoD0
    """
    # python -m scraper.usecase.youtube.get_youtube_thumbnail_url
    test_ids = ["P4jTLEnAUEs", "QajmrUjqoD0"]
    for test_id in test_ids:
        result = get_youtube_thumbnail_url(test_id)
        print(result)
