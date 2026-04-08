# api/auth.py
import os
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from core.dependencies import get_db
from core.config import settings
from core.security import get_password_hash, verify_password, create_access_token
from models.user_models import User
from schemas.user_schemas import UserCreateSchema, UserResponseSchema, UserLoginSchema, TokenResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def signup(user_data: UserCreateSchema, db: Session = Depends(get_db)):
    # 1. Check if user already exists
    existing_user = db.query(User).filter(
        User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400, detail="Email is already registered")

    # 2. Check if passwords match (if your schema supports it)
    if hasattr(user_data, 'confirm_password') and user_data.password != user_data.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")

    # 3. Hash the password
    hashed_pw = get_password_hash(user_data.password)

    # 4. The Multi-Admin Check
    # Reads the string from .env, splits it by commas, and strips out blank spaces
    admin_emails_str = os.getenv("ADMIN_EMAILS", "")
    admin_list = [email.strip()
                  for email in admin_emails_str.split(",") if email.strip()]
    is_admin_user = user_data.email in admin_list

    # 5. Save to Database
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        phone_number=user_data.phone_number,
        address=user_data.address,
        hashed_password=hashed_pw,
        is_admin=is_admin_user
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# api/auth.py (Scroll down to your login function)


@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # --- NEW: Dynamic Admin Sync on Login ---
    # Read the .env file every time someone logs in
    admin_emails_str = os.getenv("ADMIN_EMAILS", "")
    admin_list = [email.strip()
                  for email in admin_emails_str.split(",") if email.strip()]

    # Does this user belong in the admin club based on the .env file?
    should_be_admin = user.email in admin_list

    # If their database status doesn't match the .env file, update the database!
    if user.is_admin != should_be_admin:
        user.is_admin = should_be_admin
        db.commit()  # Save the upgraded/downgraded status

    # Generate the token
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}
