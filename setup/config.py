"""設定を管理するモジュール.

このモジュールはアプリケーション全体の設定を管理する.
"""

import configparser
from dataclasses import dataclass
from pathlib import Path

config = configparser.ConfigParser(interpolation=None)
config_path = Path(__file__).resolve().parent.parent / "config.ini"
config.read(config_path, encoding="utf-8")


@dataclass
class Config:
    """設定を保持するクラス.

    アプリケーション全体で使用する設定値を保持する.
    """

    # log
    LOG_DIR = config["log"]["dir"]
    LOG_FILE_NAME = config["log"]["file_name"]
    LOG_LEVEL = config["log"]["level"]
    LOG_FORMAT = config["log"]["format"]
    LOG_DATE_FORMAT = config["log"]["date_format"]

    # scraping
    SCRAPING_OUTPUT_DIR = config["scraping"]["output_dir"]
    SCRAPING_TARGET_URL = config["scraping"]["target_url"]
    SCRAPING_START_NUM = config["scraping"]["start_num"]
    SCRAPING_END_NUM = config["scraping"]["end_num"]
    SCRAPING_IMAGE_RELATIVE_DIR = config["scraping"]["image_relative_dir"]
    SCRAPING_DEFAULT_X_IMAGE = config["scraping"]["default_x_image"]
    SCRAPING_DEFAULT_YOUTUBE_IMAGE = config["scraping"][
        "default_youtube_image"
    ]

    # json
    JSON_FILE_INDEX = int(config["json"]["file_index"])

    # ymm
    YMM_REF_DIR = config["ymm"]["ref_dir"]

    # openai
    OPENAI_API_KEY = config["openai"]["api_key"]

    # others
    ENCODING: str = config["others"]["encoding"]
