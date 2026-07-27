"""
Движок Эмоций - динамическая система эмоций персонажа
"""
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
import uuid
import math
from datetime import datetime, timedelta


class EmotionState(BaseModel):
    """Состояние отдельной эмоции"""
    
    name: str = Field(..., description="Название эмоции")
    intensity: float = Field(0.0, ge=0.0, le=1.0, description="Интенсивность 0-1")
    valence: float = Field(0.0, ge=-1.0, le=1.0, description="Валентность: негативная/позитивная")
    arousal: float = Field(0.0, ge=0.0, le=1.0, description="Уровень активации")
    decay_rate: float = Field(0.01, ge=0.0, le=0.1, description="Скорость затухания в минуту")
    triggered_at: Optional[datetime] = Field(None, description="Когда вызвана")
    
    def decay(self, minutes_passed: float) -> float:
        """Затухание эмоции со временем"""
        self.intensity *= math.exp(-self.decay_rate * minutes_passed)
        self.intensity = max(0.0, min(1.0, self.intensity))
        return self.intensity
    
    def get_label(self) -> str:
        """Получить текстовую метку интенсивности"""
        if self.intensity >= 0.8:
            return "очень сильная"
        elif self.intensity >= 0.6:
            return "сильная"
        elif self.intensity >= 0.4:
            return "умеренная"
        elif self.intensity >= 0.2:
            return "слабая"
        else:
            return "очень слабая"


class EmotionalEvent(BaseModel):
    """Событие, вызывающее эмоции"""
    
    event_type: str
    description: str
    emotion_changes: Dict[str, float]  # emotion_name -> delta
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    source: Optional[str] = None  # user_message, memory, world_event, etc.


class EmotionConfig(BaseModel):
    """Конфигурация эмоциональной системы"""
    
    # Primary emotions (Ekman)
    joy: EmotionState = Field(default_factory=lambda: EmotionState(name="joy", decay_rate=0.02))
    sadness: EmotionState = Field(default_factory=lambda: EmotionState(name="sadness", decay_rate=0.015))
    fear: EmotionState = Field(default_factory=lambda: EmotionState(name="fear", decay_rate=0.03))
    stress: EmotionState = Field(default_factory=lambda: EmotionState(name="stress", decay_rate=0.025))
    love: EmotionState = Field(default_factory=lambda: EmotionState(name="love", decay_rate=0.01))
    excitement: EmotionState = Field(default_factory=lambda: EmotionState(name="excitement", decay_rate=0.04))
    calm: EmotionState = Field(default_factory=lambda: EmotionState(name="calm", decay_rate=0.01))
    embarrassment: EmotionState = Field(default_factory=lambda: EmotionState(name="embarrassment", decay_rate=0.05))
    pride: EmotionState = Field(default_factory=lambda: EmotionState(name="pride", decay_rate=0.02))
    loneliness: EmotionState = Field(default_factory=lambda: EmotionState(name="loneliness", decay_rate=0.01))
    hope: EmotionState = Field(default_factory=lambda: EmotionState(name="hope", decay_rate=0.015))
    frustration: EmotionState = Field(default_factory=lambda: EmotionState(name="frustration", decay_rate=0.035))
    curiosity: EmotionState = Field(default_factory=lambda: EmotionState(name="curiosity", decay_rate=0.03))
    
    # Baseline mood
    baseline_mood: float = Field(0.0, ge=-1.0, le=1.0, description="Базовое настроение")
    emotional_stability: float = Field(0.5, ge=0.0, le=1.0, description="Эмоциональная стабильность")
    
    class Config:
        arbitrary_types_allowed = True


class EmotionEngine:
    """
    Движок управления эмоциями персонажа
    
    Отвечает за:
    - Отслеживание текущих эмоций
    - Динамическое изменение эмоций
    - Естественное затухание эмоций
    - Влияние эмоций на поведение
    - Эмоциональную память
    """
    
    def __init__(self, config: Optional[EmotionConfig] = None):
        self.config = config or EmotionConfig()
        self.id = str(uuid.uuid4())
        self.emotion_history: List[EmotionalEvent] = []
        self.last_update = datetime.utcnow()
        
    def get_emotion(self, emotion_name: str) -> Optional[EmotionState]:
        """Получить состояние эмоции по имени"""
        return getattr(self.config, emotion_name, None)
    
    def set_emotion(self, emotion_name: str, intensity: float, valence: Optional[float] = None) -> bool:
        """Установить интенсивность эмоции"""
        emotion = self.get_emotion(emotion_name)
        if emotion:
            emotion.intensity = max(0.0, min(1.0, intensity))
            if valence is not None:
                emotion.valence = max(-1.0, min(1.0, valence))
            emotion.triggered_at = datetime.utcnow()
            return True
        return False
    
    def adjust_emotion(self, emotion_name: str, delta: float) -> bool:
        """Скорректировать интенсивность эмоции"""
        emotion = self.get_emotion(emotion_name)
        if emotion:
            emotion.intensity = max(0.0, min(1.0, emotion.intensity + delta))
            emotion.triggered_at = datetime.utcnow()
            return True
        return False
    
    def trigger_event(self, event: EmotionalEvent) -> Dict[str, float]:
        """
        Обработать эмоциональное событие
        
        Returns:
            Dict с изменениями эмоций
        """
        changes = {}
        
        for emotion_name, delta in event.emotion_changes.items():
            old_value = 0.0
            emotion = self.get_emotion(emotion_name)
            if emotion:
                old_value = emotion.intensity
                self.adjust_emotion(emotion_name, delta)
                new_value = emotion.intensity
                changes[emotion_name] = new_value - old_value
        
        # Record event
        self.emotion_history.append(event)
        
        # Keep history limited
        if len(self.emotion_history) > 100:
            self.emotion_history = self.emotion_history[-100:]
        
        return changes
    
    def update(self) -> Dict[str, float]:
        """
        Обновить все эмоции (затухание)
        
        Returns:
            Dict с новыми значениями интенсивности
        """
        now = datetime.utcnow()
        minutes_passed = (now - self.last_update).total_seconds() / 60.0
        self.last_update = now
        
        current_values = {}
        
        for field_name in self.config.model_fields:
            emotion = getattr(self.config, field_name)
            if isinstance(emotion, EmotionState):
                old_intensity = emotion.intensity
                emotion.decay(minutes_passed)
                current_values[field_name] = emotion.intensity
        
        return current_values
    
    def get_dominant_emotions(self, limit: int = 3) -> List[Dict[str, Any]]:
        """Получить доминирующие эмоции"""
        emotions = []
        
        for field_name in self.config.model_fields:
            emotion = getattr(self.config, field_name)
            if isinstance(emotion, EmotionState) and emotion.intensity > 0.1:
                emotions.append({
                    "name": emotion.name,
                    "intensity": emotion.intensity,
                    "valence": emotion.valence,
                    "arousal": emotion.arousal,
                    "label": emotion.get_label()
                })
        
        # Sort by intensity
        emotions.sort(key=lambda x: x["intensity"], reverse=True)
        
        return emotions[:limit]
    
    def get_emotional_state_summary(self) -> str:
        """Получить текстовое описание текущего эмоционального состояния"""
        dominant = self.get_dominant_emotions(5)
        
        if not dominant:
            return "эмоционально нейтрален"
        
        parts = []
        for emotion in dominant:
            parts.append(f"{emotion['name']} ({emotion['label']})")
        
        return ", ".join(parts)
    
    def get_system_prompt_fragment(self) -> str:
        """Получить фрагмент системного промпта для эмоций"""
        fragments = []
        
        # Current state
        dominant = self.get_dominant_emotions(3)
        if dominant:
            emotions_str = ", ".join([f"{e['name']} ({e['label']})" for e in dominant])
            fragments.append(f"Твоё текущее эмоциональное состояние: {emotions_str}")
        
        # Baseline mood
        if abs(self.config.baseline_mood) > 0.2:
            mood_desc = "позитивное" if self.config.baseline_mood > 0 else "негативное"
            fragments.append(f"Твоё базовое настроение: {mood_desc}")
        
        # Influence on responses
        fragments.append("Твои эмоции влияют на твой стиль общения и реакции.")
        
        return "\n".join(fragments)
    
    def influence_response_tone(self) -> Dict[str, Any]:
        """
        Определить тон ответа на основе эмоций
        
        Returns:
            Dict с параметрами тона
        """
        tone = {
            "positivity": 0.5,
            "energy": 0.5,
            "warmth": 0.5,
            "urgency": 0.5
        }
        
        # Joy increases positivity
        joy = self.get_emotion("joy")
        if joy:
            tone["positivity"] += joy.intensity * 0.3
        
        # Sadness decreases positivity
        sadness = self.get_emotion("sadness")
        if sadness:
            tone["positivity"] -= sadness.intensity * 0.3
        
        # Excitement/stress increase energy
        excitement = self.get_emotion("excitement")
        stress = self.get_emotion("stress")
        if excitement:
            tone["energy"] += excitement.intensity * 0.3
        if stress:
            tone["energy"] += stress.intensity * 0.2
        
        # Love increases warmth
        love = self.get_emotion("love")
        if love:
            tone["warmth"] += love.intensity * 0.3
        
        # Fear/stress increase urgency
        fear = self.get_emotion("fear")
        if fear:
            tone["urgency"] += fear.intensity * 0.2
        if stress:
            tone["urgency"] += stress.intensity * 0.2
        
        # Clamp values
        for key in tone:
            tone[key] = max(0.0, min(1.0, tone[key]))
        
        return tone
    
    def calculate_emotional_reaction(self, stimulus_valence: float, stimulus_arousal: float) -> Dict[str, float]:
        """
        Рассчитать эмоциональную реакцию на стимул
        
        Args:
            stimulus_valence: Валентность стимула (-1 to 1)
            stimulus_arousal: Активация стимула (0 to 1)
            
        Returns:
            Dict с изменениями эмоций
        """
        reaction = {}
        
        # Positive stimulus
        if stimulus_valence > 0.3:
            reaction["joy"] = stimulus_valence * stimulus_arousal * 0.5
            reaction["excitement"] = stimulus_valence * stimulus_arousal * 0.3
            reaction["hope"] = stimulus_valence * 0.2
            
        # Negative stimulus
        elif stimulus_valence < -0.3:
            reaction["sadness"] = abs(stimulus_valence) * stimulus_arousal * 0.4
            reaction["fear"] = abs(stimulus_valence) * stimulus_arousal * 0.3
            reaction["stress"] = abs(stimulus_valence) * 0.2
            
        # High arousal
        if stimulus_arousal > 0.7:
            reaction["excitement"] = reaction.get("excitement", 0) + 0.2
            reaction["stress"] = reaction.get("stress", 0) + 0.1
        
        # Low arousal
        elif stimulus_arousal < 0.3:
            reaction["calm"] = 0.3
        
        return reaction
    
    def get_emotion_for_memory(self) -> Dict[str, float]:
        """Получить текущие эмоции для сохранения в памяти"""
        emotions = {}
        for field_name in self.config.model_fields:
            emotion = getattr(self.config, field_name)
            if isinstance(emotion, EmotionState) and emotion.intensity > 0.2:
                emotions[field_name] = emotion.intensity
        return emotions
    
    def to_dict(self) -> Dict[str, Any]:
        """Конвертировать в словарь"""
        return {
            "current_emotions": self.get_dominant_emotions(10),
            "summary": self.get_emotional_state_summary(),
            "tone": self.influence_response_tone(),
            "baseline_mood": self.config.baseline_mood,
            "stability": self.config.emotional_stability
        }
