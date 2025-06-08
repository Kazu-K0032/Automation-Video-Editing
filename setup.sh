#!/bin/bash

# エラーが発生したら即座に終了
set -e

echo "🚀 開発環境のセットアップを開始します..."

# Pythonのバージョン確認
if ! command -v python3.12 &> /dev/null; then
    echo "❌ Python 3.12がインストールされていません"
    exit 1
fi

# 必要なシステムパッケージのインストール
echo "📦 必要なシステムパッケージをインストールします..."
sudo apt-get update
sudo apt-get install -y \
    python3.12-venv \
    python3.12-full \
    git \
    curl

# 仮想環境の作成
echo "🔧 仮想環境を作成します..."
python3.12 -m venv .venv

# 仮想環境のアクティベート
echo "✨ 仮想環境をアクティベートします..."
source .venv/bin/activate

# pipのアップグレード
echo "⬆️ pipをアップグレードします..."
pip install --upgrade pip

# 必要なPythonパッケージのインストール
echo "📚 必要なPythonパッケージをインストールします..."
pip install -r requirements.txt

# pre-commitのインストールとセットアップ
echo "🔍 pre-commitをセットアップします..."
pip install pre-commit
pre-commit install

# mypyの設定
echo "🔍 mypyの設定を確認します..."
mypy --version

echo "✅ セットアップが完了しました！"
echo "📝 以下のコマンドで仮想環境をアクティベートしてください："
echo "   source .venv/bin/activate"
