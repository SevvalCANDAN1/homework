from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/makaleler",
    tags=["Makaleler"],
)

@router.post("/", response_model=schemas.MakaleResponse, status_code=status.HTTP_201_CREATED)
async def create_new_makale(
    makale: schemas.MakaleCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.create_makale(db=db, makale=makale)

@router.get("/", response_model=List[schemas.MakaleResponse])
async def read_makaleler(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    return await crud.get_makaleler(db=db, skip=skip, limit=limit)

@router.get("/{makale_id}", response_model=schemas.MakaleResponse)
async def read_makale(
    makale_id: int,
    db: AsyncSession = Depends(get_db)
):
    db_makale = await crud.get_makale(db=db, makale_id=makale_id)
    if db_makale is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Makale bulunamadı"
        )
    return db_makale

@router.delete("/{makale_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_makale(
    makale_id: int,
    db: AsyncSession = Depends(get_db)
):
    success = await crud.delete_makale(db=db, makale_id=makale_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Makale bulunamadı"
        )
    return None
