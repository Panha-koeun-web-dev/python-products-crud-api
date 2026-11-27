from contextlib import asynccontextmanager
import os
from pathlib import Path
from sqlalchemy import select

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

try:
    from backend.database import Base, SessionLocal, engine
    from backend.models import Product, User
    from backend.routers.auth import router as auth_router
    from backend.routers.products import router as products_router
    from backend.routers.users import router as users_router
    from backend.routers.upload import router as upload_router, UPLOAD_DIR
    from backend.security import hash_password
except ImportError:
    from database import Base, SessionLocal, engine
    from models import Product, User
    from routers.auth import router as auth_router
    from routers.products import router as products_router
    from routers.users import router as users_router
    from routers.upload import router as upload_router, UPLOAD_DIR
    from security import hash_password


ADMIN_DEFAULT_EMAIL = "panha.koeun142007@gmail.com"
ADMIN_DEFAULT_PASSWORD = "password123"
ADMIN_DEFAULT_USERNAME = "panha.koeun"


def seed_default_admin():
    db = SessionLocal()
    try:
        admin_user = db.scalar(select(User).where(User.email == ADMIN_DEFAULT_EMAIL))
        if not admin_user:
            admin_user = User(
                username=ADMIN_DEFAULT_USERNAME,
                email=ADMIN_DEFAULT_EMAIL,
                hashed_password=hash_password(ADMIN_DEFAULT_PASSWORD),
                full_name="Panha Koeun (Admin)",
                role="admin",
            )
            db.add(admin_user)
            db.commit()
            print(f"[AUTH] Default admin created: {ADMIN_DEFAULT_EMAIL}")
        else:
            admin_user.role = "admin"
            admin_user.hashed_password = hash_password(ADMIN_DEFAULT_PASSWORD)
            db.commit()
            print(f"[AUTH] Default admin verified & updated: {ADMIN_DEFAULT_EMAIL}")
    except Exception as e:
        db.rollback()
        print(f"[AUTH] Admin seed note: {e}")
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    seed_default_admin()
    yield


app = FastAPI(
    title="Products CRUD & Auth API",
    description="Full-stack Products Management API with JWT Authentication, Roles, Image Uploads, and PostgreSQL",
    version="2.2.0",
    lifespan=lifespan,
)

# Enable CORS for Vue.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(products_router)
app.include_router(users_router)
app.include_router(upload_router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "app": "Products CRUD API", "version": "2.2.0"}


# Mount static uploads directory
if UPLOAD_DIR.is_dir():
    app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")


# Locate frontend dist directory
current_file = Path(__file__).resolve()
possible_dist_dirs = [
    current_file.parent.parent / "frontend" / "dist",  # root/frontend/dist
    current_file.parent / "frontend" / "dist",
    Path("frontend/dist").resolve(),
    Path("../frontend/dist").resolve(),
]

dist_dir = next((c for c in possible_dist_dirs if c.is_dir()), None)

if dist_dir:
    app.mount("/", StaticFiles(directory=str(dist_dir), html=True), name="frontend")
else:
    @app.get("/")
    def home():
        return {
            "message": "Products API is running. UI is available in the frontend dev server or after running 'npm run build' in /frontend."
        }

