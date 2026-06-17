from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Optional
from app import models, schemas

# --- MAKALELER CRUD ---

async def get_makale(db: AsyncSession, makale_id: int) -> Optional[models.Makale]:
    result = await db.execute(select(models.Makale).filter(models.Makale.id == makale_id))
    return result.scalar_one_or_none()

async def get_makaleler(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[models.Makale]:
    result = await db.execute(
        select(models.Makale)
        .order_by(models.Makale.eklenme_tarihi.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(result.scalars().all())

async def create_makale(db: AsyncSession, makale: schemas.MakaleCreate) -> models.Makale:
    db_makale = models.Makale(metin_icerigi=makale.metin_icerigi)
    db.add(db_makale)
    await db.flush()  # to populate id and default fields
    return db_makale

async def delete_makale(db: AsyncSession, makale_id: int) -> bool:
    db_makale = await get_makale(db, makale_id)
    if db_makale:
        await db.delete(db_makale)
        return True
    return False


# --- KELIMELER CRUD ---

async def get_kelime(db: AsyncSession, kelime_id: int) -> Optional[models.Kelime]:
    result = await db.execute(select(models.Kelime).filter(models.Kelime.id == kelime_id))
    return result.scalar_one_or_none()

async def get_kelimeler(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[models.Kelime]:
    result = await db.execute(
        select(models.Kelime)
        .order_by(models.Kelime.kelime)
        .offset(skip)
        .limit(limit)
    )
    return list(result.scalars().all())

async def get_kelime_by_word(db: AsyncSession, word: str) -> Optional[models.Kelime]:
    result = await db.execute(select(models.Kelime).filter(models.Kelime.kelime == word))
    return result.scalar_one_or_none()

async def create_kelime(db: AsyncSession, kelime: schemas.KelimeCreate) -> models.Kelime:
    db_kelime = models.Kelime(
        kelime=kelime.kelime,
        turkce_anlam=kelime.turkce_anlam,
        zorluk_seviyesi=kelime.zorluk_seviyesi,
        baglam_cumlesi=kelime.baglam_cumlesi
    )
    db.add(db_kelime)
    await db.flush()
    return db_kelime

async def update_kelime(
    db: AsyncSession, kelime_id: int, kelime_update: schemas.KelimeCreate
) -> Optional[models.Kelime]:
    db_kelime = await get_kelime(db, kelime_id)
    if db_kelime:
        db_kelime.kelime = kelime_update.kelime
        db_kelime.turkce_anlam = kelime_update.turkce_anlam
        db_kelime.zorluk_seviyesi = kelime_update.zorluk_seviyesi
        db_kelime.baglam_cumlesi = kelime_update.baglam_cumlesi
        await db.flush()
        return db_kelime
    return None

async def delete_kelime(db: AsyncSession, kelime_id: int) -> bool:
    db_kelime = await get_kelime(db, kelime_id)
    if db_kelime:
        await db.delete(db_kelime)
        return True
    return False
