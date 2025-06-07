import json
import os
from typing import Dict, List

from scraper.domain.comment_data import CommentData
from scraper.domain.json_data import JsonData
from setup.config import Config


class JsonRepository:
    def __init__(self, base_dir: str = "."):
        """
        JSONリポジトリの初期化

        Args:
            base_dir (str): JSONファイルを保存するベースディレクトリ
        """
        self.base_dir = base_dir

    def save_comments(
        self,
        file_name: str,  # ファイル名
        title: str,  # タイトルキーの値
        url: str,  # URLキーの値
        comments: List[CommentData],  # コメントデータ
        is_sub: bool = False,  # サブコメントかどうか
    ) -> None:
        """
        コメントデータをJSONファイルに保存する

        Args:
            file_name (str): ファイル名
            title (str): タイトル
            url (str): URL
            comments (List[CommentData]): 保存するコメントデータのリスト
            is_sub (bool): サブコメントかどうか

        Returns:
            JsonData: 保存されたデータ
        """
        json_filename = os.path.join(self.base_dir, f"{file_name}.json")
        # 既存データの読み込みまたは新規作成
        existing_data = self._load_or_create_json(json_filename)

        # 基本情報の更新
        existing_data.title = title
        existing_data.url = url
        existing_data.file_path = json_filename

        # コメントデータの更新
        if is_sub:
            comment_dicts = [self._comment_to_dict(c) for c in comments]
            existing_data.sub_comments = comment_dicts
        else:
            comment_dicts = [self._comment_to_dict(c) for c in comments]
            existing_data.main_comments = comment_dicts

        # JSONファイルに保存
        self._save_json(json_filename, existing_data)

    def _load_or_create_json(self, file_path: str) -> JsonData:
        """JSONファイルを読み込むか、新規作成する"""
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
        """JSONファイルにデータを保存する"""
        # ディレクトリが存在しない場合は作成
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "w", encoding=Config.ENCODING) as f:
            json.dump(
                data.__dict__, f, ensure_ascii=False, indent=Config.JSON_FILE_INDEX
            )

    def _comment_to_dict(self, comment: CommentData) -> Dict:
        """CommentDataオブジェクトを辞書に変換する"""
        return comment.to_dict()
