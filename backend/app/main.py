from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine, test_connection
from app.models.interaction import Interaction # Import model so SQLAlchemy registers it
from app.api.interaction import router as interaction_router
from app.api.ai_chat import router as ai_router


# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-First CRM HCP Module API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(interaction_router)
app.include_router(ai_router)


@app.get("/")
def home():
    return {
        "message": "FastAPI Server Running 🚀"
    }


@app.get("/database-check")
def database_check():
    connected = test_connection()

    if connected:
        return {
            "database": "PostgreSQL Connected Successfully ✅"
        }

    return {
        "database": "Connection Failed ❌"
    }