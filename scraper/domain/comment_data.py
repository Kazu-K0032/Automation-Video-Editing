"""コメントデータを表すドメインモデル.

このモジュールはコメントのデータ構造を定義します。
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class CommentData:
    """コメントデータを表すクラス.

    コメントの番号、本文、日時、画像パスなどの情報を保持します。
    """

    num: Optional[int] = None
    num_sub: Optional[int] = None
    comment: str = ""
    date: str = ""
    images: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """CommentDataオブジェクトを辞書に変換する.

        Returns:
            Dict[str, Any]: 変換された辞書データ.
        """
        return {
            "num": self.num,
            "num_sub": self.num_sub,
            "comment": self.comment,
            "date": self.date,
            "images": self.images,
        }
