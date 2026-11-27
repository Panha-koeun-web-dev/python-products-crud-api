from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

try:
    from backend.database import get_db
    from backend.models import User
    from backend.schemas import TokenResponse, UserLogin, UserRegister, UserResponse
    from backend.security import (
        create_access_token,
        get_current_user,
        hash_password,
        verify_password,
    )
except ImportError:
    from database import get_db
    from models import User
    from schemas import TokenResponse, UserLogin, UserRegister, UserResponse
    from security import (
        create_access_token,
        get_current_user,
        hash_password,
        verify_password,
    )

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
@router.post("/signup", response_model=TokenResponse, status_code=status.HTTP_201_CREATED, include_in_schema=False)
def register(user_in: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.scalar(
        select(User).where(
            or_(
                User.username == user_in.username.strip(),
                User.email == user_in.email.strip().lower(),
            )
        )
    )
    if existing_user:
        if existing_user.username == user_in.username.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username is already taken.",
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is already registered.",
        )

    hashed = hash_password(user_in.password)
    user = User(
        username=user_in.username.strip(),
        email=user_in.email.strip().lower(),
        hashed_password=hashed,
        full_name=user_in.full_name.strip() if user_in.full_name else None,
        role=user_in.role if user_in.role in ["user", "admin"] else "user",
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token(data={"sub": user.username, "user_id": user.id, "role": user.role})
    return TokenResponse(access_token=token, token_type="bearer", user=user)


@router.post("/login", response_model=TokenResponse)
@router.post("/signin", response_model=TokenResponse, include_in_schema=False)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    query_identifier = credentials.username.strip()
    user = db.scalar(
        select(User).where(
            or_(
                User.username == query_identifier,
                User.email == query_identifier.lower(),
            )
        )
    )

    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = create_access_token(data={"sub": user.username, "user_id": user.id, "role": user.role})
    return TokenResponse(access_token=token, token_type="bearer", user=user)


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

