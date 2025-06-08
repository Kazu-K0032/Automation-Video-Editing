"""画像ダウンロード機能を提供するモジュール.

このモジュールは画像のダウンロードと保存に関する機能を提供します。
YouTubeのサムネイル画像の取得も含みます。
"""

import os
from typing import Optional

import requests

from scraper.usecase.validate.is_valid_url import is_valid_url
from scraper.usecase.youtube.get_youtube_id import get_youtube_id
from scraper.usecase.youtube.get_youtube_thumbnail_url import (
    get_youtube_thumbnail_url,
)
from setup.config import Config


class ImageDownloader:
    """画像ダウンロードを担当するクラス."""

    # 画像の拡張子
    IMAGE_DEFAULT_EXTENSION = ".png"
    # チャンクサイズ
    CHUNK_SIZE = 1024

    def __init__(self, base_dir: str = ".") -> None:
        """画像ダウンローダーの初期化.

        Args:
            base_dir (str): 画像を保存するベースディレクトリ.
        """
        self.base_dir = base_dir

    def save_image(
        self,
        image_url: str,
        save_dir: str,
        prefix: Optional[str] = None,
    ) -> str:
        """画像をダウンロードして保存する.

        Args:
            image_url (str): ダウンロードする画像のURL.
            save_dir (str): 保存先ディレクトリ.
            prefix (Optional[str]): ファイル名のプレフィックス.

        Returns:
            str: 保存した画像のパス.
        """
        # 保存先ディレクトリの作成. 既に存在する場合は何もしない
        os.makedirs(save_dir, exist_ok=True)

        # ファイル名の生成(画像ファイルの拡張子は定数に統一)
        original_filename = os.path.basename(image_url)
        base, ext = os.path.splitext(original_filename)
        if ext.lower() != self.IMAGE_DEFAULT_EXTENSION:
            ext = self.IMAGE_DEFAULT_EXTENSION

        # prefixの状態に応じたファイル名を生成
        if not prefix:
            # プレフィックスがない場合はベース名のみを使用
            filename = f"{base}{ext}"
        elif prefix == base:
            # プレフィックスがベース名と一致する場合はプレフィックスのみを使用
            filename = f"{prefix}{ext}"
        elif prefix and all(c == "0" for c in prefix):
            # プレフィックスが0のみで構成されている場合はベース名のみを使用
            filename = f"{base}{ext}"
        else:
            # それ以外の場合はプレフィックスとベース名を結合して使用
            filename = f"{prefix}_{base}{ext}"
        save_path = os.path.join(save_dir, filename)

        # 既存ファイルのチェック
        if not os.path.exists(save_path):
            response = requests.get(image_url, stream=True)
            response.raise_for_status()
            with open(save_path, "wb") as file:
                for chunk in response.iter_content(self.CHUNK_SIZE):
                    file.write(chunk)

        return os.path.normpath(save_path).replace("\\", "/")

    def save_youtube_thumbnail(self, iframe_tag, save_dir, prefix=None) -> str:
        """HTMLタグからYouTubeのサムネイルを取得して保存し、パスを返す関数.

        取得に失敗した場合は change_img.png のパスを返す。
        Args:
            iframe_tag (Tag): iframeタグ
            save_dir (str): 保存先ディレクトリ
            prefix (Optional[str]): ファイル名のプレフィックス

        Returns:
            str: 保存した画像のパス

        """
        if not iframe_tag:
            return Config.SCRAPING_DEFAULT_YOUTUBE_IMAGE

        # srcの値を取得
        src = iframe_tag.get("src", "")

        # https: を補完してYoutubeリンクにする
        if src.startswith("//"):
            src = "https:" + src

        youtube_id = get_youtube_id(src)
        if not youtube_id:
            # 取得失敗した場合は差し替え画像
            return Config.SCRAPING_DEFAULT_YOUTUBE_IMAGE

        thumbnail_url = get_youtube_thumbnail_url(youtube_id)

        if is_valid_url(thumbnail_url):
            # サムネイルをダウンロード
            saved_path = self.save_image(
                thumbnail_url, save_dir, prefix=prefix
            )
            return saved_path
        else:
            # 取得失敗した場合は差し替え画像
            return Config.SCRAPING_DEFAULT_YOUTUBE_IMAGE
