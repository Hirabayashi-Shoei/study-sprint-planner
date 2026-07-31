# Study Sprint Planner

学習テーマ、利用可能時間、難易度を入力すると、学習時間を「理解・演習・振り返り」に配分して計画を生成するWebアプリです。生成AIを使ったAI駆動開発の課題として作成しました。

## 主な機能

- 学習テーマ、時間、難易度の入力
- 入力時間に応じた3段階の学習計画生成
- 難易度に応じた学習内容の変更
- 入力値の検証とエラー表示
- PC・スマートフォン対応の画面

## 入力・処理・出力

- 入力: 学習テーマ、利用可能時間、難易度
- 処理: 時間を理解35%、演習45%、振り返り20%に配分し、難易度別の説明文を選択
- 出力: 各段階の所要時間と具体的な学習行動

## 使用技術

- Python 3.12 標準ライブラリ
- HTML / CSS / JavaScript
- Docker / Docker Compose

外部ライブラリを使わないため、構成が単純で内容を確認しやすい設計です。

## Dockerコンテナの起動方法

### Docker Composeを使用する場合

```bash
docker compose up --build
```

ブラウザーで次を開きます。

```text
http://localhost:8000
```

終了する場合:

```bash
docker compose down
```

### Dockerコマンドを使用する場合

```bash
docker build -t study-sprint-planner .
docker run --rm -p 8000:8000 study-sprint-planner
```

## 使い方

1. 学習テーマを入力する
2. 15分から240分の範囲で時間を入力する
3. 入門・標準・発展から難易度を選ぶ
4. 「計画を生成」を押す
5. 生成された学習計画に沿って学習する

## 動作確認

```bash
curl http://localhost:8000/
curl -X POST http://localhost:8000/api/plan \
  -H 'Content-Type: application/json' \
  -d '{"topic":"ネットワーク","minutes":60,"level":"標準"}'
```

## ファイル構成

```text
study-sprint-planner/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── README.md
└── static/
    ├── index.html
    ├── style.css
    └── app.js
```

## 生成AIの利用

Microsoft 365 Copilotに、テーマ案、システム構成、Pythonサーバー、API、Dockerfile、画面デザイン、入力検証、READMEの作成を指示しました。生成されたコードを実行し、API応答とファイル構成を確認して修正しました。

## GitHub公開手順

GitHubで空のPublicリポジトリを作成した後、このフォルダーで次を実行します。

```bash
git init
git add .
git commit -m "Initial commit: Study Sprint Planner"
git branch -M main
git remote add origin https://github.com/ユーザー名/リポジトリ名.git
git push -u origin main
```

## ライセンス

授業課題として作成したサンプルです。
