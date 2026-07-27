"""
Движок Личности - система личностных параметров персонажа
"""
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
import uuid
import random


class PersonalityTrait(BaseModel):
    """Отдельный параметр личности"""
    
    name: str = Field(..., description="Название параметра")
    value: float = Field(0.0, ge=-1.0, le=1.0, description="Значение от -1 до 1")
    weight: float = Field(1.0, ge=0.0, le=2.0, description="Вес параметра")
    description: Optional[str] = Field(None, description="Описание параметра")
    
    def get_label(self) -> str:
        """Получить текстовую метку значения"""
        if self.value >= 0.8:
            return "очень высокое"
        elif self.value >= 0.5:
            return "высокое"
        elif self.value >= 0.2:
            return "слегка повышенное"
        elif self.value >= -0.2:
            return "нейтральное"
        elif self.value >= -0.5:
            return "слегка пониженное"
        elif self.value >= -0.8:
            return "пониженное"
        else:
            return "очень низкое"


class PersonalityConfig(BaseModel):
    """Конфигурация личности персонажа"""
    
    # Big Five (OCEAN)
    openness: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="openness", value=0.0, description="Открытость опыту"))
    conscientiousness: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="conscientiousness", value=0.0, description="Добросовестность"))
    extraversion: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="extraversion", value=0.0, description="Экстраверсия"))
    agreeableness: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="agreeableness", value=0.0, description="Доброжелательность"))
    neuroticism: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="neuroticism", value=0.0, description="Невротизм"))
    
    # Additional traits
    kindness: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="kindness", value=0.0, description="Доброта"))
    confidence: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="confidence", value=0.0, description="Уверенность"))
    sarcasm: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="sarcasm", value=0.0, description="Сарказм"))
    aggression: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="aggression", value=0.0, description="Агрессивность"))
    curiosity: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="curiosity", value=0.0, description="Любопытство"))
    empathy: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="empathy", value=0.0, description="Эмпатия"))
    patience: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="patience", value=0.0, description="Терпеливость"))
    intelligence: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="intelligence", value=0.0, description="Интеллект"))
    romantic_interest: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="romantic_interest", value=0.0, description="Романтический интерес"))
    jealousy: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="jealousy", value=0.0, description="Ревнивость"))
    humor: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="humor", value=0.0, description="Чувство юмора"))
    bravery: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="bravery", value=0.0, description="Храбрость"))
    optimism: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="optimism", value=0.0, description="Оптимизм"))
    anxiety: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="anxiety", value=0.0, description="Тревожность"))
    creativity: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="creativity", value=0.0, description="Креативность"))
    leadership: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="leadership", value=0.0, description="Лидерские качества"))
    social_energy: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="social_energy", value=0.0, description="Социальная энергия"))
    respect: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="respect", value=0.0, description="Уважительность"))
    loyalty: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="loyalty", value=0.0, description="Лояльность"))
    honesty: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="honesty", value=0.0, description="Честность"))
    impulsiveness: PersonalityTrait = Field(default_factory=lambda: PersonalityTrait(name="impulsiveness", value=0.0, description="Импульсивность"))
    
    class Config:
        arbitrary_types_allowed = True


class PersonalityEngine:
    """
    Движок управления личностью персонажа
    
    Отвечает за:
    - Хранение сотен параметров личности
    - Влияние параметров на поведение
    - Динамическое изменение параметров
    - Генерацию поведенческих паттернов
    """
    
    def __init__(self, config: Optional[PersonalityConfig] = None):
        self.config = config or PersonalityConfig()
        self.id = str(uuid.uuid4())
        
    def get_trait(self, trait_name: str) -> Optional[PersonalityTrait]:
        """Получить параметр личности по имени"""
        return getattr(self.config, trait_name, None)
    
    def set_trait(self, trait_name: str, value: float, weight: Optional[float] = None) -> bool:
        """Установить значение параметра личности"""
        trait = self.get_trait(trait_name)
        if trait:
            trait.value = max(-1.0, min(1.0, value))
            if weight is not None:
                trait.weight = max(0.0, min(2.0, weight))
            return True
        return False
    
    def adjust_trait(self, trait_name: str, delta: float) -> bool:
        """Скорректировать параметр личности"""
        trait = self.get_trait(trait_name)
        if trait:
            trait.value = max(-1.0, min(1.0, trait.value + delta))
            return True
        return False
    
    def get_all_traits(self) -> Dict[str, Dict[str, Any]]:
        """Получить все параметры личности"""
        traits = {}
        for field_name in self.config.model_fields:
            trait = getattr(self.config, field_name)
            if isinstance(trait, PersonalityTrait):
                traits[field_name] = {
                    "value": trait.value,
                    "weight": trait.weight,
                    "label": trait.get_label(),
                    "description": trait.description
                }
        return traits
    
    def get_system_prompt_fragment(self) -> str:
        """Получить фрагмент системного промпта для личности"""
        fragments = []
        
        # Get significant traits (absolute value > 0.3)
        significant_traits = []
        for field_name in self.config.model_fields:
            trait = getattr(self.config, field_name)
            if isinstance(trait, PersonalityTrait) and abs(trait.value) > 0.3:
                direction = "очень" if abs(trait.value) > 0.7 else "довольно"
                if trait.value > 0:
                    significant_traits.append(f"{direction} {trait.description}")
                else:
                    significant_traits.append(f"{direction} не {trait.description.lower()}")
        
        if significant_traits:
            fragments.append("Твои ключевые черты характера:")
            for trait_desc in significant_traits[:10]:  # Limit to top 10
                fragments.append(f"- {trait_desc}")
        
        # Big Five summary
        ocean_summary = self._get_ocean_summary()
        if ocean_summary:
            fragments.append(f"\nПсихологический профиль (OCEAN): {ocean_summary}")
        
        return "\n".join(fragments)
    
    def _get_ocean_summary(self) -> str:
        """Получить сводку по Big Five"""
        summaries = []
        
        ocean_mapping = {
            "openness": "Открытость",
            "conscientiousness": "Добросовестность",
            "extraversion": "Экстраверсия",
            "agreeableness": "Доброжелательность",
            "neuroticism": "Невротизм"
        }
        
        for trait_name, label in ocean_mapping.items():
            trait = getattr(self.config, trait_name)
            if abs(trait.value) > 0.3:
                level = "высокая" if trait.value > 0 else "низкая"
                summaries.append(f"{label}: {level}")
        
        return "; ".join(summaries) if summaries else ""
    
    def influence_response_style(self) -> Dict[str, Any]:
        """
        Определить стиль ответа на основе личности
        
        Returns:
            Dict с параметрами стиля ответа
        """
        style = {
            "formality": 0.0,
            "warmth": 0.0,
            "directness": 0.0,
            "verbosity": 0.0,
            "humor_chance": 0.0,
            "sarcasm_chance": 0.0,
            "emotional_intensity": 0.0
        }
        
        # Formality
        style["formality"] = (
            self.config.conscientiousness.value * 0.3 +
            self.config.respect.value * 0.3 +
            (1 - self.config.extraversion.value) * 0.2 +
            (1 - self.config.humor.value) * 0.2
        ) / 4
        
        # Warmth
        style["warmth"] = (
            self.config.kindness.value * 0.3 +
            self.config.empathy.value * 0.3 +
            self.config.agreeableness.value * 0.2 +
            self.config.optimism.value * 0.2
        ) / 4
        
        # Directness
        style["directness"] = (
            self.config.honesty.value * 0.4 +
            self.config.confidence.value * 0.3 +
            (1 - self.config.patience.value) * 0.3
        ) / 3
        
        # Verbosity
        style["verbosity"] = (
            self.config.extraversion.value * 0.3 +
            self.config.openness.value * 0.3 +
            self.config.creativity.value * 0.2 +
            (1 - self.config.conscientiousness.value) * 0.2
        ) / 4
        
        # Humor chance
        style["humor_chance"] = max(0, min(1, (self.config.humor.value + 1) / 2))
        
        # Sarcasm chance
        style["sarcasm_chance"] = max(0, min(1, (self.config.sarcasm.value + 1) / 2))
        
        # Emotional intensity
        style["emotional_intensity"] = (
            abs(self.config.neuroticism.value) * 0.4 +
            abs(self.config.extraversion.value) * 0.3 +
            abs(self.config.anxiety.value) * 0.3
        ) / 3
        
        return style
    
    def generate_behavioral_response(self, situation: str) -> str:
        """
        Сгенерировать описание поведенческой реакции на ситуацию
        
        Args:
            situation: Описание ситуации
            
        Returns:
            Описание вероятной реакции
        """
        style = self.influence_response_style()
        
        reactions = []
        
        # Determine emotional reaction
        if style["emotional_intensity"] > 0.6:
            reactions.append("эмоционально реагирует")
        elif style["emotional_intensity"] < -0.3:
            reactions.append("реагирует сдержанно")
        
        # Determine communication style
        if style["warmth"] > 0.5:
            reactions.append("проявляет теплоту")
        elif style["warmth"] < -0.3:
            reactions.append("держит дистанцию")
        
        if style["directness"] > 0.5:
            reactions.append("отвечает прямо")
        elif style["directness"] < -0.3:
            reactions.append("уклончив в ответах")
        
        # Random checks for humor/sarcasm
        if random.random() < style["humor_chance"]:
            reactions.append("добавляет юмор")
        
        if random.random() < style["sarcasm_chance"]:
            reactions.append("проявляет сарказм")
        
        return ", ".join(reactions) if reactions else "реагирует нейтрально"
    
    def update_from_interaction(self, interaction_type: str, intensity: float = 1.0) -> None:
        """
        Обновить параметры личности после взаимодействия
        
        Args:
            interaction_type: Тип взаимодействия (positive, negative, neutral, stressful, etc.)
            intensity: Интенсивность воздействия (0-1)
        """
        adjustments = {
            "positive": {
                "optimism": 0.02 * intensity,
                "kindness": 0.01 * intensity,
                "trust": 0.02 * intensity,
            },
            "negative": {
                "optimism": -0.02 * intensity,
                "trust": -0.02 * intensity,
                "anxiety": 0.02 * intensity,
            },
            "stressful": {
                "anxiety": 0.03 * intensity,
                "patience": -0.02 * intensity,
                "neuroticism": 0.01 * intensity,
            },
            "social": {
                "extraversion": 0.01 * intensity,
                "social_energy": -0.02 * intensity,  # Social battery drains
            },
        }
        
        if interaction_type in adjustments:
            for trait_name, delta in adjustments[interaction_type].items():
                self.adjust_trait(trait_name, delta)
    
    def to_dict(self) -> Dict[str, Any]:
        """Конвертировать в словарь"""
        return {
            "traits": self.get_all_traits(),
            "style": self.influence_response_style()
        }
