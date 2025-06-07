from typing import List

from bs4 import BeautifulSoup

from scraper.domain.comment_data import CommentData
from setup.logging import setup_logging


def parseTitle(html: str) -> str:
    """
    HTMLからタイトル（あにまんch用）を抽出し、整形して返す
    """
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string if soup.title else ""
    if title and ": あにまんch" in title:
        title = title.replace(": あにまんch", "")
    return title.strip() if title else ""


def parseComments(
    html: str, is_sub: bool = False  # htmlコンテンツ  # サブコメントかどうか
) -> List[CommentData]:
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
        num_element = comment.find("span", class_=comment_number)  # type: ignore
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

        # コメントデータの設定
        comments.append(
            CommentData(
                num=None if is_sub else num,
                num_sub=num if is_sub else None,
                comment=c_text,
                date=c_date,
            )
        )
        # ログ出力を改行して見やすく
        # logging.info(f"num: {num}\nc_text: {c_text}\nc_date: {c_date}")
    return comments


def getMainComments(html: str) -> List[CommentData]:
    return parseComments(html, is_sub=False)


def getSubComments(html: str) -> List[CommentData]:
    return parseComments(html, is_sub=True)


def exceptionHandling(html: str) -> list:
    return []
