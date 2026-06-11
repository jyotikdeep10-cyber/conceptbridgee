from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from dotenv import load_dotenv
import google.generativeai as genai
from rag import search_books
from memory import save_study_session, get_my_progress
from concepts import get_study_order
from prompt import SYSTEM_PROMPT
import os
import base64

load_dotenv()

app = FastAPI(title="ConceptBridge API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel(
    model_name="gemini-2.0-flash",
    system_instruction=SYSTEM_PROMPT
)

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/chat")
async def chat(
    message: str = Form(""),
    image: UploadFile = File(None)
):
    book_context = ""
    sources = []

    if message:
        results = search_books(message, k=3)
        for r in results:
            book = r.metadata['book'].replace('_',' ').title()
            book_context += f"\n[{book}]:\n{r.page_content}\n"
            sources.append(book)

    contents = []

    if image and image.filename:
        img_bytes = await image.read()
        img_b64 = base64.b64encode(img_bytes).decode()
        ext = image.filename.split('.')[-1]
        contents.append({
            "inline_data": {
                "mime_type": f"image/{ext}",
                "data": img_b64
            }
        })

    prompt = f"Book context:\n{book_context}\n\nStudent question: {message}"
    contents.append(prompt)

    response = model.generate_content(contents)
    answer = response.text

    return {
        "answer": answer,
        "sources": sources,
        "books_searched": 3
    }

@app.get("/progress")
def progress():
    return get_my_progress()

@app.post("/save")
async def save(
    topic: str = Form(...),
    understood: bool = Form(...),
    gaps: str = Form("")
):
    save_study_session(topic, understood, [gaps])
    return {"status": "saved"}

@app.get("/prereqs/{topic}")
def prereqs(topic: str):
    order = get_study_order(topic)
    return {"order": order}