from fastapi import FastAPI, UploadFile, File
import pdfplumber
from io import BytesIO
from fastapi.middleware.cors import CORSMiddleware
from app.services.resume_service import ai_score_resume  # ✅ FIXED IMPORT

app = FastAPI(
    title="ResumeIQ Analyzer API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend Running 🚀"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return {"error": "Not a PDF file"}

    try:
        pdf_bytes = await file.read()

        with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
            text = "\n".join([
                page.extract_text()
                for page in pdf.pages
                if page.extract_text()
            ])

        # 🔥 AI scoring
        result = ai_score_resume(text)

        result["extracted_text_preview"] = text[:500]

        return result

    except Exception as e:
        return {"error": str(e)}