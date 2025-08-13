from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from lingualoop_backend.config import get_settings
from lingualoop_backend.presentation.routers.auth import router as auth_router
from lingualoop_backend.presentation.routers.users import router as users_router
from lingualoop_backend.presentation.routers.workspaces import router as workspaces_router
from lingualoop_backend.presentation.routers.reviews import router as reviews_router
from lingualoop_backend.presentation.routers.ai import router as ai_router
from lingualoop_backend.presentation.routers.community import router as community_router
from lingualoop_backend.presentation.routers.webhooks import router as webhooks_router
from lingualoop_backend.presentation.routers.dashboard import router as dashboard_router
from lingualoop_backend.presentation.routers.membership import router as membership_router
from lingualoop_backend.presentation.routers.leaderboard import router as leaderboard_router
from lingualoop_backend.presentation.routers.tracker import router as tracker_router
from lingualoop_backend.presentation.routers.settings import router as settings_router

settings = get_settings()

app = FastAPI(title=settings.app_name, debug=settings.debug)

# Dev CORS (adjust in production)
# CORS (dev): 명시적 오리진 나열 (credentials 허용 시 "*" 사용 불가)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
	return {"status": "ok", "service": settings.app_name}

app.include_router(auth_router, prefix=settings.api_prefix)
app.include_router(users_router, prefix=settings.api_prefix)
app.include_router(workspaces_router, prefix=settings.api_prefix)
app.include_router(reviews_router, prefix=settings.api_prefix)
app.include_router(ai_router, prefix=settings.api_prefix)
app.include_router(community_router, prefix=settings.api_prefix)
app.include_router(webhooks_router, prefix=settings.api_prefix)
app.include_router(dashboard_router, prefix=settings.api_prefix)
app.include_router(membership_router, prefix=settings.api_prefix)
app.include_router(leaderboard_router, prefix=settings.api_prefix)
app.include_router(tracker_router, prefix=settings.api_prefix)
app.include_router(settings_router, prefix=settings.api_prefix)
