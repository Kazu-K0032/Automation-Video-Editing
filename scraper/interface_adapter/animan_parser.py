"""あにまんchのHTMLパーサー.

このモジュールはあにまんchのHTMLからコメントやタイトルを抽出する機能を提供します。
"""

import logging
from typing import List, Optional

from bs4 import BeautifulSoup, Tag

from scraper.domain.comment_data import CommentData
from scraper.infrastructure.image_downloader import ImageDownloader
from scraper.usecase.animan.get_url_prefix import get_image_url_prefix
from scraper.usecase.validate.is_valid_url import is_valid_url
from setup.logging import setup_logging


def parseTitle(html: str) -> str:
    """HTMLからタイトル（あにまんch用）を抽出し、整形して返す."""
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string if soup.title else ""
    if title and ": あにまんch" in title:
        title = title.replace(": あにまんch", "")
    return title.strip() if title else ""


def parseComments(
    html: str,  # htmlコンテンツ
    is_sub: bool = False,  # サブコメントかどうか
    image_downloader: Optional[ImageDownloader] = None,  # 画像ダウンローダー
) -> List[CommentData]:
    """HTMLからコメントを抽出し、CommentDataのリストとして返す."""
    comments = []
    setup_logging()
    # htmlからコメントを抽出
    soup = BeautifulSoup(html, "html.parser")

    comment_wrap = "commentwrap" if is_sub else "res"
    comment_number = "commentnumber" if is_sub else "resnum"
    comment_date = "commentdate" if is_sub else "resdate"
    comment_text = "commentbody" if is_sub else "t_b"

    for comment in soup.find_all("div", class_=comment_wrap):  # type: ignore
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
        if image_downloader:
            # resの範囲内の画像を取得
            for img in comment.find_all("img"):  # type: ignore
                img_url = img.get("src")  # type: ignore
                if img_url:
                    if isinstance(img_url, str) and img_url.startswith("//"):
                        img_url = f"https:{img_url}"
                    elif isinstance(img_url, str) and img_url.startswith("/"):
                        img_url = f"https://animanch.com{img_url}"
                    if isinstance(img_url, str) and is_valid_url(img_url):
                        saved_path = image_downloader.save_image(
                            img_url,
                            image_downloader.base_dir,
                            prefix=get_image_url_prefix(img_url),
                        )
                        image_paths.append(saved_path)

        # コメントデータの設定
        comments.append(
            CommentData(
                num=None if is_sub else num,
                num_sub=num if is_sub else None,
                comment=c_text,
                date=c_date,
                images=image_paths,
            )
        )
    return comments


def process_comment_images(
    self,
    comment: Tag,  # type: ignore
    save_dir: str,
    prefix: Optional[str] = None,
) -> List[str]:
    """コメント内の画像を処理する.

    Args:
        comment (Tag): コメント要素.
        save_dir (str): 保存先ディレクトリ.
        prefix (Optional[str]): ファイル名のプレフィックス.

    Returns:
        List[str]: 保存した画像のパスのリスト.
    """
    image_paths = []
    setup_logging()

    # コメント内の画像を取得
    for img in comment.find_all("img"):  # type: ignore
        logging.info("ログ開始")
        raise Exception("test")
        img_url = img.get("src")
        if not img_url:
            continue

        # URLの正規化
        if isinstance(img_url, str):
            if img_url.startswith("//"):
                img_url = f"https:{img_url}"
            elif img_url.startswith("/"):
                img_url = f"https://animanch.com{img_url}"

            if is_valid_url(img_url):
                saved_path = self.save_image(img_url, save_dir, prefix)
                image_paths.append(saved_path)

    raise Exception("test")
    # 兄弟要素の処理
    sibling = comment.next_sibling
    while sibling:
        if not hasattr(sibling, "name") or not sibling.name:
            sibling = sibling.next_sibling
            continue

        if sibling.name == "div":
            # 次のコメントまで
            if "res" in sibling.get("class", []):
                break
            if "yyi-rinker-contents" in sibling.get("class", []):
                break
            if "yyi-rinker-box" in sibling.get("class", []):
                break

            # 画像ブロックの処理
            if "compImage" in sibling.get("class", []):
                for img in sibling.find_all("img"):  # type: ignore
                    img_url = img.get("src")
                    if not img_url:
                        continue

                    if isinstance(img_url, str):
                        if img_url.startswith("//"):
                            img_url = f"https:{img_url}"
                        elif img_url.startswith("/"):
                            img_url = f"https://animanch.com{img_url}"

                        if is_valid_url(img_url):
                            saved_path = self.save_image(
                                img_url, save_dir, prefix
                            )
                            image_paths.append(saved_path)

            # 動画ブロックの処理
            if "compMovie" in sibling.get("class", []):
                iframe_tag = sibling.find("iframe")  # type: ignore
                video_thumb = self.get_youtube_thumbnail(
                    iframe_tag, save_dir, prefix
                )
                image_paths.extend(video_thumb)

        if sibling.name == "section":
            break

        sibling = sibling.next_sibling

    # Twitterの処理
    if comment.find("blockquote", class_="twitter-tweet"):  # type: ignore
        image_paths.append(f"{save_dir}/alternative/logo_twitterX.jpg")

    return image_paths
