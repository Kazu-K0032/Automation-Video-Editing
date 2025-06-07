from configparser import ConfigParser
from pathlib import Path

config = ConfigParser(interpolation=None)
config_path = Path(__file__).resolve().parent.parent / "config.ini"
config.read(config_path, encoding="utf-8")


class Config:
    # log
    LOG_DIR = config["log"]["dir"]
    LOG_FILE_NAME = config["log"]["file_name"]
    LOG_LEVEL = config["log"]["level"]
    LOG_FORMAT = config["log"]["format"]

    # scraping
    SCRAPING_OUTPUT_DIR = config["scraping"]["output_dir"]
    SCRAPING_TARGET_URL = config["scraping"]["target_url"]
    SCRAPING_START_NUM = config["scraping"]["start_num"]
    SCRAPING_END_NUM = config["scraping"]["end_num"]

    # json
    JSON_FILE_INDEX = int(config["json"]["file_index"])

    # ymm
    YMM_REF_DIR = config["ymm"]["ref_dir"]

    # openai
    OPENAI_API_KEY = config["openai"]["api_key"]

    # others
    ENCODING: str = config["others"]["encoding"]
