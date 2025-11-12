# app.py
# app.py
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI

HF_TOKEN = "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"

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=HF_TOKEN,
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "🚀 Hugging Face Chat API Backend is running!"}

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return {"error": "Message is required"}

    try:
        completion = client.chat.completions.create(
            model="meta-llama/Llama-3.2-1B-Instruct",
            messages=[{"role": "user", "content": user_message}],
        )

        choice = completion.choices[0]
        response = ""

        if hasattr(choice, "message") and "content" in choice.message:
            response = choice.message["content"]
        elif hasattr(choice, "text"):
            response = choice.text

        if not response:
            response = "⚠️ No reply received from model."

        return {"reply": response}

    except Exception as e:
        print("❌ Error:", e)
        return {"error": str(e)}



# --- Run Command ---
# Run this backend with:
# uvicorn app:app --reload
