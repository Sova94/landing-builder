/**
 * Типы для AI Roleplay Platform
 */

// ============================================
// Базовые типы
// ============================================

export type UUID = string;

export interface Timestamps {
  createdAt: string;
  updatedAt: string;
  deletedAt?: string;
}

// ============================================
// Пользователь
// ============================================

export interface User extends Timestamps {
  id: UUID;
  email: string;
  username?: string;
  fullName?: string;
  avatarUrl?: string;
  isActive: boolean;
  isVerified: boolean;
  isPremium: boolean;
  role: 'user' | 'moderator' | 'admin';
  language: string;
  timezone: string;
}

// ============================================
// Персонаж
// ============================================

export type VisibilityType = 'private' | 'public' | 'unlisted';

export interface Character extends Timestamps {
  id: UUID;
  creatorId: UUID;
  name: string;
  tagline?: string;
  description?: string;
  avatarUrl?: string;
  bannerUrl?: string;
  
  // Personality & Identity
  personalityTraits: Record<string, number>;
  voiceDescription?: string;
  greetingMessage?: string;
  
  // Scenario & World
  scenario?: string;
  worldId?: UUID;
  
  // Knowledge & Lore
  knowledgeBase: KnowledgeEntry[];
  loreEntries: LoreEntry[];
  
  // Configuration
  visibility: VisibilityType;
  category?: string;
  tags: string[];
  isNsfw: boolean;
  nsfwRules?: string;
  
  // AI Settings
  modelProvider?: string;
  modelName?: string;
  temperature: number;
  topP: number;
  topK: number;
  frequencyPenalty: number;
  presencePenalty: number;
  maxContextSize: number;
  systemPrompt?: string;
  negativePrompt?: string;
  
  // Statistics
  chatCount: number;
  likeCount: number;
  bookmarkCount: number;
  viewCount: number;
  
  // Metadata
  creatorNotes?: string;
  exampleMessages: ExampleMessage[];
}

export interface KnowledgeEntry {
  id: UUID;
  content: string;
  category?: string;
  importance: number;
}

export interface LoreEntry {
  id: UUID;
  title: string;
  content: string;
  category?: string;
  tags: string[];
}

export interface ExampleMessage {
  role: 'user' | 'assistant';
  content: string;
}

// ============================================
// Эмоции
// ============================================

export interface EmotionState {
  name: string;
  intensity: number;
  valence: number;
  arousal: number;
  label: string;
}

export interface EmotionalState {
  currentEmotions: EmotionState[];
  summary: string;
  tone: {
    positivity: number;
    energy: number;
    warmth: number;
    urgency: number;
  };
  baselineMood: number;
  stability: number;
}

// ============================================
// Отношения
// ============================================

export interface RelationshipStatus {
  id: UUID;
  characterId: UUID;
  userId: UUID;
  trust: number;
  friendship: number;
  respect: number;
  love: number;
  comfort: number;
  dependency: number;
  fear: number;
  interest: number;
  status: 'neutral' | 'friend' | 'rival' | 'lover' | 'enemy' | 'partner';
  sharedEvents: SharedEvent[];
}

export interface SharedEvent {
  id: UUID;
  type: string;
  description: string;
  timestamp: string;
  impact: number;
}

// ============================================
// Память
// ============================================

export type MemoryType = 
  | 'working' 
  | 'short' 
  | 'long' 
  | 'semantic' 
  | 'social' 
  | 'procedural' 
  | 'emotional' 
  | 'autobiographical';

export interface Memory extends Timestamps {
  id: UUID;
  characterId: UUID;
  memoryType: MemoryType;
  content: string;
  summary?: string;
  importance: number;
  confidence: number;
  emotions: Record<string, number>;
  participants: string[];
  tags: string[];
  linkedMemoryIds: UUID[];
  timestamp: string;
  lastAccessedAt?: string;
}

// ============================================
// Чат и Сообщения
// ============================================

export interface Chat extends Timestamps {
  id: UUID;
  userId: UUID;
  characterId: UUID;
  title?: string;
  isPinned: boolean;
  isArchived: boolean;
  currentEmotions: Record<string, number>;
  currentGoals: Goal[];
  lastMessageAt?: string;
}

export interface Message extends Timestamps {
  id: UUID;
  chatId: UUID;
  role: 'user' | 'assistant' | 'system';
  content: string;
  modelUsed?: string;
  tokensUsed?: number;
  generationTime?: number;
  emotions?: Record<string, number>;
  images?: string[];
  audioUrl?: string;
}

export interface Goal {
  id: UUID;
  description: string;
  progress: number;
  completed: boolean;
}

// ============================================
// Мир
// ============================================

export interface World extends Timestamps {
  id: UUID;
  creatorId: UUID;
  name: string;
  description?: string;
  calendarType: string;
  currentDate?: string;
  currentTime?: string;
  weatherSystem: boolean;
  economyEnabled: boolean;
  factions: Faction[];
  locations: Location[];
  npcs: NPC[];
  history: TimelineEntry[];
  magicSystem?: MagicSystem;
  technologyLevel: string;
  religion: Religion[];
  politics?: Politics;
  visibility: VisibilityType;
}

export interface Faction {
  id: UUID;
  name: string;
  description: string;
  alignment: string;
  power: number;
}

export interface Location {
  id: UUID;
  name: string;
  description: string;
  type: string;
  coordinates?: { x: number; y: number };
}

export interface NPC {
  id: UUID;
  name: string;
  role: string;
  relationshipToFactions: Record<string, number>;
}

export interface TimelineEntry {
  id: UUID;
  date: string;
  event: string;
  impact: number;
}

export interface MagicSystem {
  enabled: boolean;
  rules: string[];
  types: string[];
}

export interface Religion {
  id: UUID;
  name: string;
  beliefs: string[];
  followers: number;
}

export interface Politics {
  system: string;
  leaders: string[];
  tensions: Record<string, number>;
}

// ============================================
// AI Провайдеры
// ============================================

export interface AIProvider extends Timestamps {
  id: UUID;
  userId?: UUID;
  name: string;
  providerType: string;
  baseUrl?: string;
  models: AIModel[];
  defaultModel?: string;
  isActive: boolean;
  isSystem: boolean;
}

export interface AIModel {
  id: string;
  name: string;
  contextWindow: number;
  supportsVision: boolean;
  supportsStreaming: boolean;
  costPerToken?: number;
}

// ============================================
// API Responses
// ============================================

export interface ApiResponse<T> {
  data?: T;
  error?: ApiError;
  success: boolean;
}

export interface ApiError {
  code: string;
  message: string;
  details?: Record<string, string[]>;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  pageSize: number;
  totalPages: number;
}

// ============================================
// Формы
// ============================================

export interface CreateCharacterForm {
  name: string;
  tagline?: string;
  description?: string;
  avatarUrl?: string;
  bannerUrl?: string;
  visibility: VisibilityType;
  category?: string;
  tags: string[];
  isNsfw: boolean;
  greetingMessage?: string;
  voiceDescription?: string;
  scenario?: string;
  personalityTraits: Record<string, number>;
}

export interface SendMessageForm {
  content: string;
  images?: string[];
}

// ============================================
// Настройки
// ============================================

export interface UserSettings {
  language: string;
  theme: 'dark' | 'light' | 'system';
  notifications: boolean;
  soundEnabled: boolean;
  autoSaveChats: boolean;
  showAdvancedSettings: boolean;
}