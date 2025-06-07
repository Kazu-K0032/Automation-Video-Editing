from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass
class CommentData:
    num: Optional[int] = None
    num_sub: Optional[int] = None
    comment: str = ""
    date: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """CommentDataオブジェクトを辞書に変換する"""
        return {
            "num": self.num,
            "num_sub": self.num_sub,
            "comment": self.comment,
            "date": self.date,
        }
