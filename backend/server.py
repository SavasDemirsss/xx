from fastapi import FastAPI, APIRouter, HTTPException, UploadFile, File, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime, timezone, timedelta
import jwt
from passlib.context import CryptContext

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI(title="OSINT Intelligence Platform", version="1.0.0")
api_router = APIRouter(prefix="/api")

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
JWT_SECRET = os.environ.get('JWT_SECRET', 'osint-platform-secret-key-2025')

# Models
class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    full_name: str
    role: str = "analyst"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserCreate(BaseModel):
    email: str
    password: str
    full_name: str

class LoginRequest(BaseModel):
    email: str
    password: str

class Investigation(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    target_type: str
    target_value: str
    status: str = "in_progress"
    user_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    results: Dict = Field(default_factory=dict)

# Auth utilities
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=7)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, JWT_SECRET, algorithm="HS256")

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        user_email = payload.get("sub")
        if not user_email:
            raise HTTPException(status_code=401, detail="Invalid token")
        user = await db.users.find_one({"email": user_email}, {"_id": 0})
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        return User(**user)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid authentication")

# Auth routes
@api_router.post("/auth/register")
async def register(user_data: UserCreate):
    existing = await db.users.find_one({"email": user_data.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(user_data.password)
    user = User(email=user_data.email, full_name=user_data.full_name)
    user_dict = user.model_dump()
    user_dict['password'] = hashed_password
    user_dict['created_at'] = user_dict['created_at'].isoformat()
    
    await db.users.insert_one(user_dict)
    token = create_access_token({"sub": user.email})
    return {"token": token, "user": user}

@api_router.post("/auth/login")
async def login(login_data: LoginRequest):
    user = await db.users.find_one({"email": login_data.email})
    if not user or not verify_password(login_data.password, user['password']):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({"sub": user['email']})
    user.pop('password')
    user.pop('_id', None)
    return {"token": token, "user": User(**user)}

@api_router.get("/auth/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# Import intelligence modules
from intelligence.digital_footprint import router as digital_footprint_router
from intelligence.social_media import router as social_media_router
from intelligence.facial_recognition import router as facial_router
from intelligence.person_search import router as person_router
from intelligence.technical_recon import router as technical_router
from intelligence.public_records import router as public_records_router
from intelligence.financial_intel import router as financial_router
from intelligence.geospatial import router as geospatial_router
from intelligence.ai_analysis import router as ai_router
from intelligence.dark_web import router as dark_web_router
from intelligence.admin_system import router as admin_router
from intelligence.reporting import router as reporting_router

# Include all intelligence routers
api_router.include_router(digital_footprint_router, prefix="/intelligence/digital-footprint", tags=["Digital Footprint"])
api_router.include_router(social_media_router, prefix="/intelligence/social-media", tags=["Social Media"])
api_router.include_router(facial_router, prefix="/intelligence/facial-recognition", tags=["Facial Recognition"])
api_router.include_router(person_router, prefix="/intelligence/person-search", tags=["Person Search"])
api_router.include_router(technical_router, prefix="/intelligence/technical-recon", tags=["Technical Recon"])
api_router.include_router(public_records_router, prefix="/intelligence/public-records", tags=["Public Records"])
api_router.include_router(financial_router, prefix="/intelligence/financial", tags=["Financial Intel"])
api_router.include_router(geospatial_router, prefix="/intelligence/geospatial", tags=["Geospatial"])
api_router.include_router(ai_router, prefix="/ai", tags=["AI Analysis"])
api_router.include_router(dark_web_router, prefix="/intelligence/dark-web", tags=["Dark Web"])
api_router.include_router(admin_router, prefix="/admin", tags=["Admin"])
api_router.include_router(reporting_router, prefix="/reports", tags=["Reports"])

# Health check
@api_router.get("/health")
async def health_check():
    return {
        "status": "operational",
        "modules": {
            "digital_footprint": "active",
            "social_media": "active",
            "facial_recognition": "active",
            "person_search": "active",
            "technical_recon": "active",
            "public_records": "active",
            "financial_intel": "active",
            "geospatial": "active",
            "ai_analysis": "active",
            "dark_web": "active",
            "admin_system": "active",
            "reporting": "active"
        }
    }

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
