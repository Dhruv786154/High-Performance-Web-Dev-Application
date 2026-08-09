from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
import models, schemas, auth, cache

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if username already exists
    existing_user = db.query(models.User).filter(models.User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")

    # Check if email already exists
    existing_email = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash password and create user
    hashed_pw = auth.hash_password(user.password)
    new_user = models.User(username=user.username, email=user.email, password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Find user
    db_user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    # Verify password
    if not auth.verify_password(form_data.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    # Create JWT token
    access_token = auth.create_access_token(data={"sub": db_user.username})

    # Save session in Redis
    session_key = f"session:{db_user.username}"
    cache.set_cache(session_key, {
        "user_id": db_user.id,
        "username": db_user.username,
        "email": db_user.email
    }, ttl=3600)

    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me")
def get_my_profile(current_user: str = Depends(auth.get_current_user)):
    return {"message": f"Welcome {current_user}! This is a protected route."}


@router.get("/profile/{user_id}")
def get_profile(user_id: int, db: Session = Depends(get_db)):
    cache_key = f"user_profile:{user_id}"

    # Step 1: Check Redis first
    cached_data = cache.get_cache(cache_key)
    if cached_data:
        return {"source": "cache", "data": cached_data}

    # Step 2: Not in cache → fetch from PostgreSQL
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user_data = {
        "id": user.id,
        "username": user.username,
        "email": user.email
    }

    # Step 3: Save to Redis for next time
    cache.set_cache(cache_key, user_data, ttl=60)

    return {"source": "database", "data": user_data}