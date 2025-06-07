# HTTP通信のラッパー

from typing import Optional

import requests


class HttpClient:
    def getHTML(
        self, url: str, headers: Optional[dict] = None, timeout: int = 10
    ) -> str:
        """
        HTTP GETリクエストを実行し、レスポンスを返す

        Args:
          url (str): リクエストを送信するURL
          headers (Optional[dict]): リクエストヘッダー
          timeout (int): リクエストタイムアウト時間

        Returns:
          str: レスポンスのテキスト
        """
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()  # エラーがあれば例外を発生
        return response.text
