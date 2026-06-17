from contextlib import asynccontextmanager
from typing import List
from fastapi import FastAPI, HTTPException
from app.database import engine, Base
from app.routers import makaleler, kelimeler, analiz
from app import schemas
from app.services.nlp_service import nlp_service
from app.services.translation_service import translation_service

# Create database tables at startup using the async lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        # Create all tables defined in models
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Clean up and close connection pool
    await engine.dispose()

app = FastAPI(
    title="Asenkron Sözlük ve Makale API",
    description="FastAPI, Async SQLAlchemy ve SQLite (aiosqlite) ile geliştirilmiş asenkron REST API.",
    version="1.0.0",
    lifespan=lifespan
)

# Register routers
app.include_router(makaleler.router)
app.include_router(kelimeler.router)
app.include_router(analiz.router)


@app.get("/")
async def root():
    return {
        "status": "healthy",
        "message": "Asenkron REST API altyapısı çalışıyor.",
        "docs_url": "/docs"
    }


@app.post("/analyze-text", response_model=List[schemas.AnalyzeTextResponse])
async def analyze_text_endpoint(
    payload: schemas.AnalyzeTextRequest
):
    """
    Takes English text input, performs tokenization/lemmatization, filters B2/C1 words,
    translates them to Turkish, and returns the result with context sentences.
    """
    try:
        # 1. NLP analysis to find B2 and C1 words
        analysis_results = nlp_service.analyze_text(payload.text)
        
        response_data = []
        # 2. Iterate and translate each word
        for item in analysis_results:
            word = item["word"]
            level = item["level"]
            context_sentence = item["sentences"][0] if item["sentences"] else ""
            
            # Translate using our TranslationService
            turkish_translation = translation_service.translate_word(word)
            
            response_data.append(
                schemas.AnalyzeTextResponse(
                    kelime=word,
                    turkce=turkish_translation,
                    seviye=level,
                    baglam=context_sentence
                )
            )
            
        return response_data
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Metin analizi veya çeviri işlemi sırasında hata oluştu: {str(e)}"
        )

