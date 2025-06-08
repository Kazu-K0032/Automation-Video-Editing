"""設定を管理するモジュール.

このモジュールはアプリケーション全体の設定を管理する.
"""

import configparser
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

config = configparser.ConfigParser(interpolation=None)
config_path = Path(__file__).resolve().parent.parent / "config.ini"
config.read(config_path, encoding="utf-8")


@dataclass
class Config:
    """設定を保持するクラス.

    アプリケーション全体で使用する設定値を保持する.
    """

    base_dir: str
    save_dir: str
    log_dir: str
    log_level: str
    log_format: str
    log_date_format: str
    log_file: str
    log_file_max_bytes: int
    log_file_backup_count: int
    log_file_encoding: str
    log_file_mode: str
    log_file_delay: bool
    log_file_errors: Optional[str]

    # scraping
    SCRAPING_OUTPUT_DIR = config["scraping"]["output_dir"]
    SCRAPING_TARGET_URL = config["scraping"]["target_url"]
    SCRAPING_START_NUM = config["scraping"]["start_num"]
    SCRAPING_END_NUM = config["scraping"]["end_num"]
    SCRAPING_IMAGE_RELATIVE_DIR = config["scraping"]["image_relative_dir"]

    # json
    JSON_FILE_INDEX = int(config["json"]["file_index"])

    # ymm
    YMM_REF_DIR = config["ymm"]["ref_dir"]

    # openai
    OPENAI_API_KEY = config["openai"]["api_key"]

    # others
    ENCODING: str = config["others"]["encoding"]
