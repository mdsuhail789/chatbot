from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

app = FastAPI(title="Chatbot API")

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure Gemini AI
api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "your_api_key_here":
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")
else:
    model = None

class MessageDict(BaseModel):
    role: str
    content: str

class ChatMessage(BaseModel):
    message: str
    history: list[MessageDict] = []

class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"status": "Backend is running!"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(chat: ChatMessage):
    user_message = chat.message
    
    if not model:
        # Fallback if no API key is provided
        return ChatResponse(
            response="I am set up to use Google Gemini, but I need an API key! Please get a free API key from Google AI Studio and put it in the `backend/.env` file."
        )
        
    try:
        gemini_history = []
        for msg in chat.history:
            role = "user" if msg.role != "assistant" else "model"
            gemini_history.append({"role": role, "parts": [msg.content]})
            
        chat_session = model.start_chat(history=gemini_history)
        response = chat_session.send_message(user_message)
        bot_response = response.text
    except Exception as e:
        print("Error generating response:", e)
        bot_response = "Sorry, my AI brain encountered an error."

    return ChatResponse(response=bot_response)

if __name__ == "__main__":
    import uvicorn
    # Run the server on port 8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True) 