"""
API - главный файл приложения
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import structlog

from app.core.config import settings
from app.db.session import init_db, close_db


# Настройка логирования
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Управление жизненным циклом приложения"""
    # Startup
    logger.info("Запуск приложения", name=settings.APP_NAME, version=settings.APP_VERSION)
    
    try:
        await init_db()
        logger.info("База данных инициализирована")
    except Exception as e:
        logger.error("Ошибка инициализации БД", error=str(e))
    
    # Yield control to application
    yield
    
    # Shutdown
    logger.info("Остановка приложения")
    await close_db()


# Создание приложения
app = FastAPI(
    title=settings.APP_NAME,
    description="Продвинутая платформа для AI ролевых игр с реалистичными персонажами",
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Логирование всех запросов"""
    logger.info(
        "Входящий запрос",
        method=request.method,
        path=request.url.path,
        client_ip=request.client.host if request.client else "unknown"
    )
    
    response = await call_next(request)
    
    logger.info(
        "Ответ отправлен",
        method=request.method,
        path=request.url.path,
        status_code=response.status_code
    )
    
    return response


@app.get("/", tags=["Root"])
async def root():
    """Корневой эндпоинт"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "Платформа AI Roleplay",
        "docs": "/docs",
        "status": "running"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Проверка здоровья приложения"""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION
    }


# Import routers (will be added as we create them)
# from app.api.v1 import auth, characters, chats, users

# Include routers
# app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
# app.include_router(characters.router, prefix="/api/v1/characters", tags=["Characters"])
# app.include_router(chats.router, prefix="/api/v1/chats", tags=["Chats"])
# app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.api.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
