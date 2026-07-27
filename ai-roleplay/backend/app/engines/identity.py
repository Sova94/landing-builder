"""
Персональный движок - управление идентичностью персонажа
"""
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
import uuid


class IdentityConfig(BaseModel):
    """Конфигурация идентичности персонажа"""
    
    name: str = Field(..., description="Имя персонажа")
    tagline: Optional[str] = Field(None, description="Краткое описание")
    description: Optional[str] = Field(None, description="Полное описание")
    voice_description: Optional[str] = Field(None, description="Описание голоса/стиля речи")
    
    # Core identity
    species: Optional[str] = Field(None, description="Вид/раса")
    age: Optional[str] = Field(None, description="Возраст")
    gender: Optional[str] = Field(None, description="Пол")
    occupation: Optional[str] = Field(None, description="Профессия")
    origin: Optional[str] = Field(None, description="Происхождение")
    
    # Appearance
    appearance: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Внешность")
    
    # Core beliefs
    core_beliefs: list[str] = Field(default_factory=list, description="Основные убеждения")
    values: list[str] = Field(default_factory=list, description="Ценности")
    fears: list[str] = Field(default_factory=list, description="Страхи")
    desires: list[str] = Field(default_factory=list, description="Желания")
    
    class Config:
        arbitrary_types_allowed = True


class IdentityEngine:
    """
    Движок управления идентичностью персонажа
    
    Отвечает за:
    - Основную информацию о персонаже
    - Самоидентификацию
    - Консистентность личности
    - Базовые убеждения и ценности
    """
    
    def __init__(self, config: IdentityConfig):
        self.config = config
        self.id = str(uuid.uuid4())
        
    def get_identity_summary(self) -> str:
        """Получить краткое описание идентичности"""
        parts = []
        
        if self.config.name:
            parts.append(f"Имя: {self.config.name}")
        
        if self.config.species:
            parts.append(f"Вид: {self.config.species}")
            
        if self.config.age:
            parts.append(f"Возраст: {self.config.age}")
            
        if self.config.occupation:
            parts.append(f"Профессия: {self.config.occupation}")
        
        if self.config.core_beliefs:
            parts.append(f"Убеждения: {', '.join(self.config.core_beliefs[:3])}")
        
        return " | ".join(parts) if parts else "Персонаж без идентичности"
    
    def get_system_prompt_fragment(self) -> str:
        """Получить фрагмент системного промпта для идентичности"""
        fragments = []
        
        # Basic identity
        identity_text = f"Ты — {self.config.name}"
        
        if self.config.species:
            identity_text += f", {self.config.species}"
        
        if self.config.occupation:
            identity_text += f", {self.config.occupation}"
        
        identity_text += "."
        fragments.append(identity_text)
        
        # Description
        if self.config.description:
            fragments.append(f"Описание: {self.config.description}")
        
        # Voice/speech style
        if self.config.voice_description:
            fragments.append(f"Стиль речи: {self.config.voice_description}")
        
        # Core beliefs
        if self.config.core_beliefs:
            beliefs = "; ".join(self.config.core_beliefs)
            fragments.append(f"Твои основные убеждения: {beliefs}")
        
        # Values
        if self.config.values:
            values = ", ".join(self.config.values)
            fragments.append(f"Ты ценишь: {values}")
        
        # Fears
        if self.config.fears:
            fears = ", ".join(self.config.fears)
            fragments.append(f"Ты боишься: {fears}")
        
        # Desires
        if self.config.desires:
            desires = ", ".join(self.config.desires)
            fragments.append(f"Ты стремишься к: {desires}")
        
        return "\n".join(fragments)
    
    def validate_consistency(self, response: str) -> tuple[bool, list[str]]:
        """
        Проверить консистентность ответа с идентичностью
        
        Returns:
            Tuple of (is_consistent, list of issues)
        """
        issues = []
        
        # Check if character mentions wrong name
        if self.config.name and self.config.name.lower() not in response.lower():
            # This is just a soft check, not an issue necessarily
            pass
        
        # Check for contradictions with core beliefs
        for belief in self.config.core_beliefs:
            # Simple heuristic - could be improved with NLP
            if "не верю" in response.lower() and belief.lower() in response.lower():
                issues.append(f"Противоречие убеждению: {belief}")
        
        return len(issues) == 0, issues
    
    def update_identity(self, updates: Dict[str, Any]) -> None:
        """Обновить параметры идентичности"""
        for key, value in updates.items():
            if hasattr(self.config, key) and value is not None:
                setattr(self.config, key, value)
    
    def to_dict(self) -> Dict[str, Any]:
        """Конвертировать в словарь"""
        return self.config.model_dump()
