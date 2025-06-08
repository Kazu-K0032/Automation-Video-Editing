"""JSONファイルの読み書きを行うリポジトリ.

このモジュールはコメントデータをJSONファイルとして保存・読み込みする機能を提供します。
ファイルの読み書きに関する基本的な操作をカプセル化し、ドメイン層とのインターフェースを提供します。
"""

import json
import os
from typing import Dict, List

from scraper.domain.comment_data import CommentData
from scraper.domain.json_data import JsonData
from setup.config import Config


class JsonRepository:
    """JSONファイルの読み書きを行うリポジトリクラス.

    このクラスは、コメントデータをJSONファイルとして保存・読み込みする機能を提供します。
    ファイルの存在チェック、読み込み、保存などの基本的な操作をカプセル化します。
    """

    def __init__(self, base_dir: str = ".") -> None:
        """JSONリポジトリの初期化.

        Args:
            base_dir (str): JSONファイルを保存するベースディレクトリ.
                デフォルトはカレントディレクトリ(".").
        """
        self.base_dir = base_dir

    def save_comments(
        self,
        file_name: str,
        title: str,
        url: str,
        comments: List[CommentData],
        is_sub: bool = False,
    ) -> None:
        """コメントデータをJSONファイルに保存する.

        Args:
            file_name (str): 保存するJSONファイルの名前（拡張子なし）.
            title (str): コメントのタイトル.
            url (str): コメントのURL.
            comments (List[CommentData]): 保存するコメントデータのリスト.
            is_sub (bool): サブコメントかどうかのフラグ.
                デフォルトはFalse（メインコメント）.

        Raises:
            OSError: ファイルの書き込みに失敗した場合.
            json.JSONDecodeError: JSONのエンコードに失敗した場合.
        """
        json_filename = os.path.join(self.base_dir, f"{file_name}.json")
        existing_data = self._load_or_create_json(json_filename)

        existing_data.title = title
        existing_data.url = url
        existing_data.file_path = json_filename

        comment_dicts = [self._comment_to_dict(c) for c in comments]
        if is_sub:
            existing_data.sub_comments = comment_dicts
        else:
            existing_data.main_comments = comment_dicts

        self._save_json(json_filename, existing_data)

    def _load_or_create_json(self, file_path: str) -> JsonData:
        """JSONファイルを読み込むか、新規作成する.

        Args:
            file_path (str): 読み込むJSONファイルのパス.

        Returns:
            JsonData: 読み込んだデータまたは新規作成したデータ.

        Raises:
            json.JSONDecodeError: JSONファイルの解析に失敗した場合.
        """
        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding=Config.ENCODING) as f:
                    data = json.load(f)
                    return JsonData(**data)
            except json.JSONDecodeError:
                # JSONファイルが破損している場合は新規作成
                return JsonData()

        return JsonData()

    def _save_json(self, file_path: str, data: JsonData) -> None:
        """JSONファイルにデータを保存する.

        Args:
            file_path (str): 保存先のファイルパス.
            data (JsonData): 保存するデータ.

        Raises:
            OSError: ファイルの書き込みに失敗した場合.
            json.JSONDecodeError: JSONのエンコードに失敗した場合.
        """
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "w", encoding=Config.ENCODING) as f:
            json.dump(
                data.__dict__,
                f,
                ensure_ascii=False,
                indent=Config.JSON_FILE_INDEX,
            )

    def _comment_to_dict(self, comment: CommentData) -> Dict:
        """CommentDataオブジェクトを辞書に変換する.

        Args:
            comment (CommentData): 変換するコメントデータ.

        Returns:
            Dict: 変換された辞書データ.
        """
        return comment.to_dict()
