
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Optional
from phishdetect.infer import predict

app = FastAPI(title="Phishing Detection API", version="0.1.0")

class EmailIn(BaseModel):
    subject: str = ""
    body: str = ""
    from_email: Optional[str] = ""
    reply_to: Optional[str] = ""
    urls: List[str] = Field(default_factory=list)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict_email(payload: EmailIn):
    result = predict(
        subject=payload.subject,
        body=payload.body,
        from_email=payload.from_email or "",
        reply_to=payload.reply_to or "",
        urls=payload.urls or []
    )
    label_name = "phishing" if result["label"] == 1 else "legit"
    return {"prediction": label_name, "probability": result["probability"]}
