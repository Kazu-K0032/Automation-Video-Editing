import logging

from setup.logging import setup_logging


def main():
    # ロギングの設定
    setup_logging()

    # ログの出力テスト
    logging.info("ログ開始")


if __name__ == "__main__":
    main()
