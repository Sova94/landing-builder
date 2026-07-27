"""
Модели базы данных
"""
from sqlalchemy import Column, String, Text, Boolean, DateTime, Integer, Float, ForeignKey, Index, JSON, UUID as SQLUUID
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.sql import func
import uuid

Base = declarative_base()


def generate_uuid() -> str:
    """Генерация UUID"""
    return str(uuid.uuid4())


class User(Base):
    """Пользователь платформы"""
    __tablename__ = "users"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255))
    avatar_url = Column(String(512))
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    is_premium = Column(Boolean, default=False)
    role = Column(String(50), default="user")  # user, moderator, admin
    language = Column(String(10), default="ru")
    timezone = Column(String(50), default="UTC")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True), nullable=True)  # Soft delete
    
    # Relationships
    characters = relationship("Character", back_populates="creator", cascade="all, delete-orphan")
    chats = relationship("Chat", back_populates="user", cascade="all, delete-orphan")
    relationships = relationship("CharacterUserRelationship", back_populates="user", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index('ix_users_email_deleted', 'email', 'deleted_at'),
    )


class Character(Base):
    """AI Персонаж"""
    __tablename__ = "characters"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    creator_id = Column(SQLUUID, ForeignKey("users.id"), nullable=False)
    
    # Basic info
    name = Column(String(255), nullable=False, index=True)
    tagline = Column(String(512))  # Краткое описание
    description = Column(Text)  # Полное описание
    avatar_url = Column(String(512))
    banner_url = Column(String(512))
    
    # Personality & Identity
    personality_traits = Column(JSONB, default=dict)  # Параметры личности
    voice_description = Column(Text)  # Описание голоса/стиля речи
    greeting_message = Column(Text)  # Приветственное сообщение
    
    # Scenario & World
    scenario = Column(Text)  # Сценарий
    world_id = Column(SQLUUID, ForeignKey("worlds.id"))
    
    # Knowledge & Lore
    knowledge_base = Column(JSONB, default=list)  # Факты о персонаже
    lore_entries = Column(JSONB, default=list)  # Записи лора
    
    # Configuration
    visibility = Column(String(20), default="private")  # private, public, unlisted
    category = Column(String(100))
    tags = Column(JSONB, default=list)
    is_nsfw = Column(Boolean, default=False)
    nsfw_rules = Column(Text)
    
    # AI Settings
    model_provider = Column(String(50))
    model_name = Column(String(100))
    temperature = Column(Float, default=0.7)
    top_p = Column(Float, default=0.9)
    top_k = Column(Integer, default=40)
    frequency_penalty = Column(Float, default=0.0)
    presence_penalty = Column(Float, default=0.0)
    max_context_size = Column(Integer, default=8192)
    system_prompt = Column(Text)
    negative_prompt = Column(Text)
    
    # Statistics
    chat_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    bookmark_count = Column(Integer, default=0)
    view_count = Column(Integer, default=0)
    
    # Metadata
    creator_notes = Column(Text)
    example_messages = Column(JSONB, default=list)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    creator = relationship("User", back_populates="characters")
    world = relationship("World", back_populates="characters")
    memories = relationship("Memory", back_populates="character", cascade="all, delete-orphan")
    chats = relationship("Chat", back_populates="character", cascade="all, delete-orphan")
    user_relationships = relationship("CharacterUserRelationship", back_populates="character", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index('ix_characters_name_deleted', 'name', 'deleted_at'),
        Index('ix_characters_category_visibility', 'category', 'visibility'),
    )


class World(Base):
    """Мир для персонажей"""
    __tablename__ = "worlds"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    creator_id = Column(SQLUUID, ForeignKey("users.id"), nullable=False)
    
    name = Column(String(255), nullable=False)
    description = Column(Text)
    
    # World settings
    calendar_type = Column(String(50), default="gregorian")
    current_date = Column(String(50))
    current_time = Column(String(20))
    weather_system = Column(Boolean, default=True)
    economy_enabled = Column(Boolean, default=False)
    
    # World data
    factions = Column(JSONB, default=list)
    locations = Column(JSONB, default=list)
    npcs = Column(JSONB, default=list)
    history = Column(JSONB, default=list)
    magic_system = Column(JSONB, default=dict)
    technology_level = Column(String(100))
    religion = Column(JSONB, default=list)
    politics = Column(JSONB, default=dict)
    
    visibility = Column(String(20), default="private")
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    characters = relationship("Character", back_populates="world")
    
    __table_args__ = (
        Index('ix_worlds_name_deleted', 'name', 'deleted_at'),
    )


class Chat(Base):
    """Чат между пользователем и персонажем"""
    __tablename__ = "chats"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    user_id = Column(SQLUUID, ForeignKey("users.id"), nullable=False)
    character_id = Column(SQLUUID, ForeignKey("characters.id"), nullable=False)
    
    title = Column(String(255))
    is_pinned = Column(Boolean, default=False)
    is_archived = Column(Boolean, default=False)
    
    # Current state
    current_emotions = Column(JSONB, default=dict)
    current_goals = Column(JSONB, default=list)
    last_message_at = Column(DateTime(timezone=True))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="chats")
    character = relationship("Character", back_populates="chats")
    messages = relationship("Message", back_populates="chat", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index('ix_chats_user_character', 'user_id', 'character_id'),
    )


class Message(Base):
    """Сообщение в чате"""
    __tablename__ = "messages"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    chat_id = Column(SQLUUID, ForeignKey("chats.id"), nullable=False)
    
    role = Column(String(20), nullable=False)  # user, assistant, system
    content = Column(Text, nullable=False)
    
    # AI metadata
    model_used = Column(String(100))
    tokens_used = Column(Integer)
    generation_time = Column(Float)
    
    # Emotional state at message time
    emotions = Column(JSONB, default=dict)
    
    # Attachments
    images = Column(JSONB, default=list)
    audio_url = Column(String(512))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    chat = relationship("Chat", back_populates="messages")
    
    __table_args__ = (
        Index('ix_messages_chat_created', 'chat_id', 'created_at'),
    )


class Memory(Base):
    """Элемент памяти персонажа"""
    __tablename__ = "memories"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    character_id = Column(SQLUUID, ForeignKey("characters.id"), nullable=False)
    
    # Memory types: working, short, long, semantic, social, procedural, emotional, autobiographical
    memory_type = Column(String(50), nullable=False)
    
    content = Column(Text, nullable=False)
    summary = Column(Text)
    
    # Importance and confidence
    importance = Column(Float, default=0.5)  # 0-1
    confidence = Column(Float, default=1.0)  # 0-1
    
    # Emotional context
    emotions = Column(JSONB, default=dict)
    
    # Vector embedding (stored in Qdrant, reference here)
    embedding_ref = Column(String(255))
    
    # Context
    participants = Column(JSONB, default=list)
    tags = Column(JSONB, default=list)
    linked_memory_ids = Column(JSONB, default=list)
    
    # Temporal
    timestamp = Column(DateTime(timezone=True), default=func.now())
    decay_rate = Column(Float, default=0.01)  # Скорость забывания
    last_accessed_at = Column(DateTime(timezone=True))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    character = relationship("Character", back_populates="memories")
    
    __table_args__ = (
        Index('ix_memories_character_type', 'character_id', 'memory_type'),
        Index('ix_memories_importance', 'importance'),
    )


class CharacterUserRelationship(Base):
    """Отношения между персонажем и пользователем"""
    __tablename__ = "character_user_relationships"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    character_id = Column(SQLUUID, ForeignKey("characters.id"), nullable=False)
    user_id = Column(SQLUUID, ForeignKey("users.id"), nullable=False)
    
    # Relationship parameters (0-100)
    trust = Column(Integer, default=0)
    friendship = Column(Integer, default=0)
    respect = Column(Integer, default=0)
    love = Column(Integer, default=0)
    comfort = Column(Integer, default=0)
    dependency = Column(Integer, default=0)
    fear = Column(Integer, default=0)
    interest = Column(Integer, default=0)
    
    # History
    shared_events = Column(JSONB, default=list)
    promises = Column(JSONB, default=list)
    arguments = Column(JSONB, default=list)
    
    # Status
    status = Column(String(50), default="neutral")  # neutral, friend, rival, lover, etc.
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    character = relationship("Character", back_populates="user_relationships")
    user = relationship("User", back_populates="relationships")
    
    __table_args__ = (
        Index('ix_relationships_character_user', 'character_id', 'user_id', unique=True),
    )


class AIProvider(Base):
    """Конфигурация AI провайдера"""
    __tablename__ = "ai_providers"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    user_id = Column(SQLUUID, ForeignKey("users.id"), nullable=True)  # null for system providers
    
    name = Column(String(100), nullable=False)
    provider_type = Column(String(50), nullable=False)  # openai, anthropic, ollama, etc.
    
    api_key = Column(String(512))  # Encrypted
    base_url = Column(String(512))
    
    models = Column(JSONB, default=list)
    default_model = Column(String(100))
    
    is_active = Column(Boolean, default=True)
    is_system = Column(Boolean, default=False)
    
    # Rate limits
    requests_per_minute = Column(Integer)
    tokens_per_minute = Column(Integer)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    __table_args__ = (
        Index('ix_providers_user_type', 'user_id', 'provider_type'),
    )


class AuditLog(Base):
    """Лог аудита действий"""
    __tablename__ = "audit_logs"
    
    id = Column(SQLUUID, primary_key=True, default=generate_uuid)
    user_id = Column(SQLUUID, ForeignKey("users.id"), nullable=True)
    
    action = Column(String(100), nullable=False)
    resource_type = Column(String(50))
    resource_id = Column(SQLUUID)
    
    old_values = Column(JSONB)
    new_values = Column(JSONB)
    
    ip_address = Column(String(45))
    user_agent = Column(String(512))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    __table_args__ = (
        Index('ix_audit_logs_user_action', 'user_id', 'action'),
        Index('ix_audit_logs_created', 'created_at'),
    )
