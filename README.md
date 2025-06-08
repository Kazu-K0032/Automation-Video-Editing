# 動画編集自動化システム

## ディレクトリ構成

シンプルな責務分離型で構成します。


## 注意事項
- このプロジェクトはデータ処理に特化しており、フロントエンドとの連携は行いません

## 導入手順

### 前提条件
- Python 3.12
- Git

### セットアップ手順
1. リポジトリをクローン
```bash
git clone <repository-url>
cd <repository-name>
```

2. セットアップスクリプトを実行
```bash
chmod +x setup.sh
./setup.sh
```

3. 仮想環境をアクティベート
```bash
source .venv/bin/activate
```

4. 動作確認
```bash
pre-commit run --all-files
```

## 開発

### 注意点

- setup_logging関数を何度も追加しない(追加した分同じ値がログに出力されるため)
  - 書き方は`logging.info("data: %s", data)`のような形式で書く(カスタムフォーマットを適用させるため)
