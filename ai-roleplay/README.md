# AI Roleplay Platform - Платформа Ролевых Игр с ИИ 🎭

Продвинутая SaaS-платформа для создания интеллектуальных AI-персонажей с реалистичными личностями, долговременной памятью, эмоциями, отношениями и мирами.

## 🎯 Архитектура

Платформа состоит из независимых движков:

### Движки Персонажа
- **Identity Engine** - Управление идентичностью персонажа
- **Personality Engine** - Система личностных параметров
- **Emotion Engine** - Динамическая система эмоций
- **Relationship Engine** - Отношения с пользователями
- **Memory Engine** - Долговременная и кратковременная память
- **Knowledge Engine** - База знаний персонажа
- **Lore Engine** - Лор и история мира
- **World Engine** - Симмуляция мира
- **Decision Engine** - Принятие решений
- **Prompt Builder** - Построение промптов
- **Model Router** - Маршрутизация к AI-моделям
- **Context Builder** - Управление контекстом
- **Speech Engine** - Стиль речи
- **Scenario Engine** - Сценарии и сюжеты

### Поддерживаемые AI-модели
- OpenAI (GPT-4, GPT-4 Turbo)
- Anthropic Claude
- Google Gemini
- DeepSeek
- OpenRouter
- Groq
- Mistral
- Together AI
- Fireworks
- Cohere
- xAI
- Ollama
- LM Studio
- llama.cpp
- vLLM
- SGLang
- KoboldCPP
- Open WebUI
- Text Generation WebUI
- Custom OpenAI Compatible API

## 🚀 Быстрый старт

### Предварительные требования
- Python 3.11+
- Node.js 20+
- PostgreSQL 15+
- Redis 7+
- Qdrant 1.8+

### Установка Backend

```bash
cd ai-roleplay/backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Настройте .env
alembic upgrade head
uvicorn app.api.main:app --reload
```

### Установка Frontend

```bash
cd ai-roleplay/frontend
npm install
cp .env.example .env
npm run dev
```

### Docker Compose

```bash
docker-compose up -d
```

## 🏗️ Технологический стек

### Backend
- **FastAPI** - Веб-фреймворк
- **SQLAlchemy 2.0** - ORM
- **Alembic** - Миграции БД
- **Celery** - Фоновые задачи
- **Redis** - Кэш и брокер сообщений
- **Qdrant** - Векторная база данных
- **PostgreSQL** - Основная БД
- **JWT** - Аутентификация
- **WebSockets** - Real-time общение

### Frontend
- **Next.js 14** - React фреймворк
- **TypeScript** - Типизация
- **TailwindCSS** - Стилизация
- **React Query** - Управление серверным состоянием
- **Zustand** - Глобальное состояние
- **Framer Motion** - Анимации
- **React Hook Form** - Формы
- **shadcn/ui** - UI компоненты

## 📁 Структура проекта

```
ai-roleplay/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # API эндпоинты
│   │   ├── core/            # Конфигурация, безопасность
│   │   ├── db/              # Подключение к БД, миграции
│   │   ├── models/          # SQLAlchemy модели
│   │   ├── services/        # Бизнес-логика
│   │   └── engines/         # AI движки
│   └── tests/
├── frontend/
│   ├── src/
│   │   ├── app/             # Next.js страницы
│   │   ├── components/      # React компоненты
│   │   ├── lib/             # Утилиты
│   │   ├── store/           # Zustand хранилища
│   │   ├── hooks/           # Custom hooks
│   │   ├── types/           # TypeScript типы
│   │   └── i18n/            # Локализация
│   └── public/
└── docs/                    # Документация
```

## 🔐 Безопасность

- Rate Limiting
- CSRF Protection
- XSS Protection
- SQL Injection Protection
- Шифрование чувствительных данных
- Secrets Manager
- Audit Log
- RBAC (Role-Based Access Control)

## 🌍 Локализация

Все интерфейсы на русском языке с поддержкой неограниченного количества языков.

## 📊 Масштабируемость

- Горизонтальное масштабирование
- Микросервисная архитектура
- Кэширование на всех уровнях
- Оптимизированные запросы к БД
- Виртуальные списки на фронтенде
- Lazy Loading
- Background Jobs

## 📝 Лицензия

MIT

## 👥 Команда

NLP-Core-Team
