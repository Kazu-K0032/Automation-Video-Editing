"""ロギングの設定."""

import logging
from pathlib import Path
from typing import Any, Optional

from setup.config import Config

# 各キーのデフォルトの最大長
DEFAULT_MAX_LENGTH = 25
# 各キーごとの最大長（Noneなら無制限）
KEY_MAX_LENGTHS = {
    "images": None,
}


def setup_logging():
    """ロギングの設定を行う."""
    # ─── ログファイルパス準備 ─────────────────────────────
    log_dir = Path(Config.LOG_DIR)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / Config.LOG_FILE_NAME
    log_level = getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO)

    # ─── ルートロガー初期化 ───────────────────────────────
    logger = logging.getLogger()
    logger.setLevel(log_level)
    logger.handlers.clear()

    # ─── カスタムフォーマッタ定義 ───────────────────────
    class CustomFormatter(logging.Formatter):
        def format(self, record: logging.LogRecord) -> str:
            # 引数で渡された dataclass / namedtuple / リスト の整形
            if record.args:
                new_args = []
                for arg in record.args:
                    # dataclass/namedtuple
                    if hasattr(arg, "__dict__") or hasattr(arg, "_asdict"):
                        new_args.append(
                            _format_dataclass(
                                arg, max_length=DEFAULT_MAX_LENGTH
                            )
                        )
                        continue
                    # リストorタプルかつ中身が dataclass 相当
                    if (
                        isinstance(arg, (list, tuple))
                        and arg
                        and all(
                            hasattr(x, "__dict__") or hasattr(x, "_asdict")
                            for x in arg
                        )
                    ):
                        formatted_items = [
                            _format_dataclass(x, max_length=DEFAULT_MAX_LENGTH)
                            for x in arg
                        ]
                        new_args.append("\n\n".join(formatted_items))
                        continue
                    # その他
                    new_args.append(arg)
                record.args = tuple(new_args)

            # msg 自体が dataclass/namedtuple
            elif hasattr(record.msg, "__dict__") or hasattr(
                record.msg, "_asdict"
            ):
                record.msg = _format_dataclass(
                    record.msg, max_length=DEFAULT_MAX_LENGTH
                )
                record.args = ()

            return super().format(record)

    # ─── ハンドラ＆フォーマッタ登録 ─────────────────────
    formatter = CustomFormatter(
        fmt=Config.LOG_FORMAT, datefmt=Config.LOG_DATE_FORMAT
    )

    file_handler = logging.FileHandler(log_file, encoding=Config.ENCODING)
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger


def _format_value(
    value: Any, max_length: Optional[int] = DEFAULT_MAX_LENGTH
) -> str:
    """値を文字列化し、max_length=Noneなら制限なし、数値なら超えたら省略記号を付与."""
    # まず文字列化
    if isinstance(value, (list, tuple)):
        s = "[" + ", ".join(str(v) for v in value) + "]"
    elif isinstance(value, dict):
        s = "{" + ", ".join(f"{k}: {v}" for k, v in value.items()) + "}"
    else:
        s = str(value)

    # 制限なしならそのまま返す
    if max_length is None:
        return s

    # 制限ありなら切り詰め
    return s if len(s) <= max_length else s[:max_length] + "..."


def _format_dataclass(obj: Any, max_length: int = DEFAULT_MAX_LENGTH) -> str:
    """Dataclassやnamedtupleのようなオブジェクトを整形する.

    Args:
        obj: 整形対象のオブジェクト
        max_length: 値の最大長（Noneなら無制限）

    Returns:
        str: 整形された文字列
    """
    if hasattr(obj, "__dict__"):
        attrs = obj.__dict__
    elif hasattr(obj, "_asdict"):
        attrs = obj._asdict()
    else:
        return str(obj)

    lines = []
    for k, v in attrs.items():
        limit = KEY_MAX_LENGTHS.get(k, max_length)  # ←ここでキー個別設定を適用
        lines.append(f"{k}: {_format_value(v, limit)}")
    return "\n".join(lines)
