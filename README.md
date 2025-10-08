# WebSocket Server for Railway

Pythonとwebsocketsライブラリを使用したシンプルなWebSocketサーバー

## ローカルでの実行

```bash
# 依存関係のインストール
pip install -r requirements.txt

# サーバー起動
python server.py
```

サーバーは `ws://localhost:8000` で起動します。

## Railwayへのデプロイ

### 方法1: GitHub連携

1. GitHubリポジトリを作成
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/websocket-server.git
git push -u origin main
```

2. [Railway](https://railway.app)にログイン
3. "New Project" → "Deploy from GitHub repo"
4. リポジトリを選択してデプロイ

### 方法2: Railway CLI

```bash
# Railway CLIのインストール
npm i -g @railway/cli

# ログイン
railway login

# プロジェクト初期化
railway init

# デプロイ
railway up
```

## 接続方法

デプロイ後、RailwayダッシュボードでURLを確認：
- `wss://your-app.railway.app` で接続

## テスト用クライアント

```python
import asyncio
import websockets

async def test_client():
    uri = "ws://localhost:8000"  # または wss://your-app.railway.app
    async with websockets.connect(uri) as websocket:
        # メッセージ送信
        await websocket.send("Hello Server!")

        # レスポンス受信
        response = await websocket.recv()
        print(f"Received: {response}")

asyncio.run(test_client())
```
