from fastapi import FastAPI, Request, Header, HTTPException
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage, ImageMessage
import uvicorn
from dotenv import load_dotenv
import os
# 讀取 .env 檔案
load_dotenv()

# 從環境變數中撈出資料
ID = os.getenv("ID")
secret = os.getenv("SECRET")
app = FastAPI()

# LINE 設定

line_bot_api = LineBotApi(ID)
handler = WebhookHandler(secret)

@app.get("/")
def read_root():
    return {"status": "LINE Bot is running", "swagger_docs": "/docs"}

# test the return function is working
@app.post("/callback")
async def callback(request: Request, x_line_signature: str = Header(None)):
    body = await request.body()
    try:
        handler.handle(body.decode("utf-8"), x_line_signature)
    except InvalidSignatureError:
        raise HTTPException(status_code=400, detail="Invalid signature")
    return "OK"

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    user_input = event.message.text
    # 這裡未來可以串接資料庫
    reply_msg = f"您查詢的編號是：{user_input}\n價格：$100\n數量：50"
    line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reply_msg))

if __name__ == "__main__":
    # 啟動伺服器
    uvicorn.run(app, host="0.0.0.0", port=5000)