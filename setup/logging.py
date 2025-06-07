import logging
from pathlib import Path

from setup.config import Config


def setup_logging():
    """
    ロギングの設定を行う
    """
    # ログディレクトリの作成
    log_dir = Path(Config.LOG_DIR)
    log_dir.mkdir(parents=True, exist_ok=True)

    # ログファイルのパス
    log_file = log_dir / Config.LOG_FILE_NAME

    # ログレベルの設定
    log_level = getattr(logging, Config.LOG_LEVEL.upper())

    # ロガーの設定
    logger = logging.getLogger()
    logger.setLevel(log_level)

    # ファイルハンドラの設定
    file_handler = logging.FileHandler(log_file, encoding=Config.ENCODING)
    file_handler.setLevel(log_level)

    # フォーマッタの設定
    formatter = logging.Formatter(Config.LOG_FORMAT)
    file_handler.setFormatter(formatter)

    # ハンドラの追加
    logger.addHandler(file_handler)

    return logger
