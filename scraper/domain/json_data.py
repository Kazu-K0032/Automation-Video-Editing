"""JSONデータを扱うためのドメインクラス."""

from dataclasses import dataclass, field
from typing import Dict, List


# 作成するJSONデータのデータクラス
@dataclass
class JsonData:
    """JSONデータを表すクラス."""

    title: str = ""
    url: str = ""
    file_path: str = ""
    main_comments: List[Dict] = field(default_factory=list)
    sub_comments: List[Dict] = field(default_factory=list)
