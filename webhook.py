from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

@app.get("/")
def home():
    return {"message": "WhatsApp Watcher Running 🚀"}

class TextMessage(BaseModel):
    body: str

class Message(BaseModel):
    from_: str = Field(..., alias="from")
    text: TextMessage
    type: str

class Value(BaseModel):
    messages: List[Message]

class Change(BaseModel):
    value: Value

class Entry(BaseModel):
    changes: List[Change]

class WhatsAppMessage(BaseModel):
    entry: List[Entry]

@app.post("/webhook")
async def whatsapp_webhook(data: WhatsAppMessage):
    # Example: print first message
    msg = data.entry[0].changes[0].value.messages[0]
    print("Sender:", msg.from_)
    print("Message:", msg.text.body)
    return {"status": "received"}
