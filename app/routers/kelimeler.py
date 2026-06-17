from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/kelimeler",
    tags=["Kelimeler"],
)

@router.post("/", response_model=schemas.KelimeResponse, status_code=status.HTTP_201_CREATED)
async def create_new_kelime(
    kelime: schemas.KelimeCreate,
    db: AsyncSession = Depends(get_db)
):
    # Check if the word already exists to keep entries clean
    existing = await crud.get_kelime_by_word(db=db, word=kelime.kelime)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"'{kelime.kelime}' kelimesi zaten sistemde kayıtlı."
        )
    return await crud.create_kelime(db=db, kelime=kelime)

@router.get("/", response_model=List[schemas.KelimeResponse])
async def read_kelimeler(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    return await crud.get_kelimeler(db=db, skip=skip, limit=limit)

@router.get("/{kelime_id}", response_model=schemas.KelimeResponse)
async def read_kelime(
    kelime_id: int,
    db: AsyncSession = Depends(get_db)
):
    db_kelime = await crud.get_kelime(db=db, kelime_id=kelime_id)
    if db_kelime is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kelime bulunamadı"
        )
    return db_kelime

@router.put("/{kelime_id}", response_model=schemas.KelimeResponse)
async def update_existing_kelime(
    kelime_id: int,
    kelime_update: schemas.KelimeCreate,
    db: AsyncSession = Depends(get_db)
):
    db_kelime = await crud.update_kelime(db=db, kelime_id=kelime_id, kelime_update=kelime_update)
    if db_kelime is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kelime bulunamadı veya güncellenemedi"
        )
    return db_kelime

@router.delete("/{kelime_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_kelime(
    kelime_id: int,
    db: AsyncSession = Depends(get_db)
):
    success = await crud.delete_kelime(db=db, kelime_id=kelime_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kelime bulunamadı"
        )
    return None
