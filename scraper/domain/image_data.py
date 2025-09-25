"""画像データを表すドメインモデル.

このモジュールは画像のデータ構造を定義する.
"""

from dataclasses import dataclass


# 作成するJSONデータのデータクラス
@dataclass
class ImageData:
    """画像データを表すクラス.

    画像のURLや保存パスなどの情報を保持する.
    """

    url: str
    save_path: str
    title: str = ""
