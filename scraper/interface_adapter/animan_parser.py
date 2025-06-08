"""あにまんchのHTMLパーサー.

このモジュールはあにまんchのHTMLからコメントやタイトルを抽出する機能を提供します。
"""

from typing import List, Optional, Set, Union

from bs4 import BeautifulSoup, Tag
from bs4.element import PageElement

from scraper.domain.comment_data import CommentData
from scraper.infrastructure.image_downloader import ImageDownloader
from scraper.usecase.animan.get_image_url_prefix import get_image_url_prefix
from scraper.usecase.validate.is_valid_url import is_valid_url
from setup.config import Config


def parseTitle(html: str) -> str:
    """HTMLからタイトル（あにまんch用）を抽出し、整形して返す."""
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string if soup.title else ""
    if title and ": あにまんch" in title:
        title = title.replace(": あにまんch", "")
    return title.strip() if title else ""


def parse_comments(
    html: str,  # htmlコンテンツ
    is_sub: bool = False,  # サブコメントかどうか
    image_downloader: Optional[ImageDownloader] = None,  # 画像ダウンローダー
) -> List[CommentData]:
    """HTMLからコメントを抽出し、CommentDataのリストとして返す."""
    comments = []
    # htmlからコメントを抽出
    soup = BeautifulSoup(html, "html.parser")

    comment_wrap = "commentwrap" if is_sub else "res"
    comment_number = "commentnumber" if is_sub else "resnum"
    comment_date = "commentdate" if is_sub else "resdate"
    comment_text = "commentbody" if is_sub else "t_b"

    # コメント要素を取得
    comment_elements = soup.find_all(
        "div", class_=comment_wrap
    )  # type: ignore

    for comment in comment_elements:
        # コメント番号の抽出
        num_element = comment.find(  # type: ignore
            "span", class_=comment_number  # type: ignore
        )
        if num_element is None:
            continue
        num = (
            int(num_element.text)
            if num_element and num_element.text.isdigit()
            else None
        )

        # コメント本文の抽出
        c_text = comment.find("div", class_=comment_text)  # type: ignore
        c_text = c_text.get_text(strip=True) if c_text else ""

        # コメント日時の抽出
        c_date = comment.find("span", class_=comment_date)  # type: ignore
        c_date = c_date.get_text(strip=True) if c_date else ""

        # 画像の処理（画像ダウンローダーが指定されている場合）
        image_paths = []
        if image_downloader and not is_sub:
            image_paths = _process_comment_images(comment, image_downloader)

        # コメントデータの設定
        data = CommentData(
            num=None if is_sub else num,
            num_sub=num if is_sub else None,
            comment=c_text,
            date=c_date,
            images=image_paths,
        )
        comments.append(data)

    return comments


def _process_comment_images(
    comment: Union[BeautifulSoup, Tag, PageElement],
    image_downloader: ImageDownloader,
) -> List[str]:
    """コメント内の画像を処理する.

    Args:
        comment (Union[BeautifulSoup, Tag, PageElement]): コメント要素.
        image_downloader (ImageDownloader): 画像ダウンローダー.

    Returns:
        List[str]: 保存した画像のパスのリスト.
    """
    image_paths = []
    processed_urls: Set[str] = set()
    image_urls: List[Optional[str]] = []

    # コメント内の画像を収集
    for img in comment.find_all("img"):  # type: ignore
        img_url = img.get("src")  # type: ignore
        image_urls.append(img_url)  # type: ignore

    # 兄弟要素をたどって画像も収集
    sibling: Optional[Union[Tag, PageElement]] = comment.next_sibling
    while sibling:
        if not hasattr(sibling, "name") or not sibling.name:  # type: ignore
            sibling = sibling.next_sibling  # type: ignore
            continue

        if sibling.name == "div":  # type: ignore
            # 次のコメントまでのブロックを取得
            break_classes = [
                "res",
                "yyi-rinker-contents",
                "yyi-rinker-box",
            ]
            if any(
                cls in sibling.get("class", [])  # type: ignore
                for cls in break_classes
            ):
                break

            # 画像ブロックの処理
            if "compImage" in sibling.get("class", []):  # type: ignore
                for img in sibling.find_all("img"):  # type: ignore
                    img_url = img.get("src")  # type: ignore
                    image_urls.append(img_url)  # type: ignore

            # 動画ブロックの処理
            if "compMovie" in sibling.get("class", []):  # type: ignore
                iframe_tag = sibling.find("iframe")  # type: ignore
                if iframe_tag:
                    video_thumb = image_downloader.save_youtube_thumbnail(
                        iframe_tag, image_downloader.base_dir
                    )
                    if video_thumb:
                        image_paths.append(video_thumb)

        if sibling.name == "section":  # type: ignore
            break

        sibling = sibling.next_sibling  # type: ignore

    # 収集した画像URLを処理
    for img_url in image_urls:
        if saved_path := _process_image_url(
            img_url, image_downloader, processed_urls
        ):
            image_paths.append(saved_path)

    # Twitterの処理（兄弟要素のループの外に移動）
    if comment.find("blockquote", class_="twitter-tweet"):  # type: ignore
        saved_path = Config.SCRAPING_DEFAULT_X_IMAGE
        image_paths.append(saved_path)

    return image_paths


def _process_image_url(
    img_url: Optional[str],
    image_downloader: ImageDownloader,
    processed_urls: Set[str],
) -> Optional[str]:
    """画像URLを処理する.

    Args:
        img_url (Optional[str]): 画像のURL
        image_downloader (ImageDownloader): 画像ダウンローダー
        processed_urls (Set[str]): 処理済みのURLセット

    Returns:
        Optional[str]: 保存した画像のパス、処理できない場合はNone
    """
    if not img_url or not isinstance(img_url, str):
        return None

    if img_url in processed_urls:
        return None

    if img_url.startswith("//"):
        # プロトコル相対URLに対応
        img_url = f"https:{img_url}"
    elif img_url.startswith("/"):
        # パス相対URLに対応
        img_url = f"https://animanch.com{img_url}"

    if not is_valid_url(img_url):
        return None

    processed_urls.add(img_url)
    return image_downloader.save_image(
        img_url,
        image_downloader.base_dir,
        prefix=get_image_url_prefix(img_url),
    )
