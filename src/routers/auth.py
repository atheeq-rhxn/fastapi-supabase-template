from fastapi import APIRouter, HTTPException

from ..schemas.auth import Token, UserCreate, UserRead
from ..services.auth import sign_in_user, sign_up_user

router = APIRouter()


@router.post("/signup", response_model=UserRead)
async def signup(user: UserCreate):
    try:
        response = sign_up_user(user.email, user.password)
        return UserRead(
            id=str(response.user.id),
            email=response.user.email,
            access_token=response.session.access_token if response.session else None,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=Token)
async def login(user: UserCreate):
    try:
        response = sign_in_user(user.email, user.password)
        return Token(
            access_token=response.session.access_token,
            refresh_token=response.session.refresh_token,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))