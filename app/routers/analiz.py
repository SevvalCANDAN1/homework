from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app import crud, schemas
from app.database import get_db
from app.services.nlp_service import nlp_service

router = APIRouter(
    prefix="/analiz",
    tags=["Metin Analizi"],
)

@router.post("/", response_model=schemas.AnalysisResponse)
async def analyze_english_text(
    payload: schemas.AnalysisRequest,
    db: AsyncSession = Depends(get_db)
):
    # 1. Optionally save the original text to the Makaleler table
    article_id = None
    if payload.save_article:
        makale_schema = schemas.MakaleCreate(metin_icerigi=payload.text)
        db_makale = await crud.create_makale(db=db, makale=makale_schema)
        # Flush/Commit happens inside database dependency or explicit flush
        await db.flush()
        article_id = db_makale.id
    
    # 2. Analyze the text using the NLP service
    analysis_results = nlp_service.analyze_text(payload.text)
    
    # 3. Optionally save the extracted B2/C1 words to the Kelimeler table
    if payload.save_words:
        for item in analysis_results:
            # Map levels: B2 -> 4, C1 -> 5
            difficulty = 4 if item["level"] == "B2" else 5
            
            # Check if this word already exists in the database
            existing = await crud.get_kelime_by_word(db=db, word=item["word"])
            if not existing:
                context_sentence = item["sentences"][0] if item["sentences"] else None
                # Create the word with default placeholder values
                kelime_schema = schemas.KelimeCreate(
                    kelime=item["word"],
                    turkce_anlam=f"Anlam girilmedi ({item['level']})",
                    zorluk_seviyesi=difficulty,
                    baglam_cumlesi=context_sentence
                )
                await crud.create_kelime(db=db, kelime=kelime_schema)
                
    return schemas.AnalysisResponse(
        article_id=article_id,
        extracted_words=[
            schemas.WordAnalysisResponse(
                word=item["word"],
                level=item["level"],
                pos=item["pos"],
                sentences=item["sentences"]
            )
            for item in analysis_results
        ]
    )
