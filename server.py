import asyncio
import websockets
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 接続中のクライアントを管理
connected_clients = set()

async def handler(websocket):
    """WebSocket接続ハンドラー"""
    # クライアント接続
    connected_clients.add(websocket)
    logger.info(f"New client connected. Total clients: {len(connected_clients)}")

    try:
        async for message in websocket:
            logger.info(f"Received message: {message}")

            # 全クライアントにブロードキャスト
            websockets.broadcast(connected_clients, message)

    except websockets.exceptions.ConnectionClosed:
        logger.info("Client connection closed")
    finally:
        # クライアント切断
        connected_clients.remove(websocket)
        logger.info(f"Client disconnected. Total clients: {len(connected_clients)}")

async def main():
    """メイン関数"""
    # RailwayはPORT環境変数を設定
    port = int(os.environ.get("PORT", 8000))

    logger.info(f"Starting WebSocket server on port {port}")

    async with websockets.serve(handler, "0.0.0.0", port):
        logger.info(f"WebSocket server is running on ws://0.0.0.0:{port}")
        await asyncio.Future()  # 永続的に実行

if __name__ == "__main__":
    asyncio.run(main())
