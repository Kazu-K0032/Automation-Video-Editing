"""画像ダウンロード機能を提供するモジュール.

このモジュールは画像のダウンロードと保存に関する機能を提供します。
YouTubeのサムネイル画像の取得も含みます。
"""

import os
from typing import Optional

import requests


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

        # 例: prefix=1234567890, base=image, ext=.png → 1234567890_image.png
        filename = f"{prefix}_{base}{ext}" if prefix else f"{base}{ext}"
        save_path = os.path.join(save_dir, filename)

        # 既存ファイルのチェック
        if not os.path.exists(save_path):
            response = requests.get(image_url, stream=True)
            response.raise_for_status()
            with open(save_path, "wb") as file:
                for chunk in response.iter_content(self.CHUNK_SIZE):
                    file.write(chunk)

        return os.path.normpath(save_path).replace("\\", "/")
