from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

# --- MAKALELER SCHEMAS ---

class MakaleBase(BaseModel):
    metin_icerigi: str = Field(..., description="Makalenin metin içeriği")

class MakaleCreate(MakaleBase):
    pass

class MakaleResponse(MakaleBase):
    id: int
    eklenme_tarihi: datetime

    model_config = ConfigDict(from_attributes=True)


# --- KELIMELER SCHEMAS ---

class KelimeBase(BaseModel):
    kelime: str = Field(..., max_length=100, description="Yabancı dildeki kelime")
    turkce_anlam: str = Field(..., max_length=200, description="Kelimenin Türkçe karşılığı/anlamı")
    zorluk_seviyesi: int = Field(..., ge=1, le=5, description="Zorluk seviyesi (1 ile 5 arası)")
    baglam_cumlesi: Optional[str] = Field(None, description="Kelimenin içinde geçtiği örnek/bağlam cümlesi")

class KelimeCreate(KelimeBase):
    pass

class KelimeResponse(KelimeBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# --- ANALYSIS SCHEMAS ---

from typing import List

class AnalysisRequest(BaseModel):
    text: str = Field(..., description="Analiz edilecek İngilizce metin")
    save_article: bool = Field(False, description="Metni 'Makaleler' tablosuna kaydetmek ister misiniz?")
    save_words: bool = Field(False, description="Bulunan zor/akademik kelimeleri 'Kelimeler' tablosuna kaydetmek ister misiniz?")

class WordAnalysisResponse(BaseModel):
    word: str
    level: str
    pos: str
    sentences: List[str]

class AnalysisResponse(BaseModel):
    article_id: Optional[int] = None
    extracted_words: List[WordAnalysisResponse]


class AnalyzeTextResponse(BaseModel):
    kelime: str
    turkce: str
    seviye: str
    baglam: str


class AnalyzeTextRequest(BaseModel):
    text: str = Field(..., description="Analiz edilecek İngilizce metin")



