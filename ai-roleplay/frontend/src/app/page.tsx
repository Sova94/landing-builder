'use client'

import Link from 'next/link'
import { motion } from 'framer-motion'
import { Sparkles, MessageSquare, Users, Brain, Heart, Zap } from 'lucide-react'

export default function Home() {
  const features = [
    {
      icon: Brain,
      title: 'Умные персонажи',
      description: 'Персонажи с реалистичными личностями, памятью и эмоциями'
    },
    {
      icon: Heart,
      title: 'Отношения',
      description: 'Развивающиеся отношения с каждым пользователем'
    },
    {
      icon: MessageSquare,
      title: 'Глубокие диалоги',
      description: 'Контекстные разговоры с долговременной памятью'
    },
    {
      icon: Users,
      title: 'Маркетплейс',
      description: 'Делитесь персонажами с сообществом'
    },
    {
      icon: Zap,
      title: 'Мульти-модели',
      description: 'Поддержка всех популярных AI провайдеров'
    },
    {
      icon: Sparkles,
      title: 'Миры',
      description: 'Создавайте целые миры для ваших персонажей'
    }
  ]

  return (
    <main className="min-h-screen bg-gradient-to-b from-background via-background to-purple-950/20">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20 text-center">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
        >
          <h1 className="text-5xl md:text-7xl font-bold mb-6 bg-gradient-to-r from-purple-400 via-pink-400 to-purple-400 bg-clip-text text-transparent">
            AI Roleplay Platform
          </h1>
          <p className="text-xl md:text-2xl text-muted-foreground mb-8 max-w-3xl mx-auto">
            Создавайте интеллектуальных цифровых существ с реалистичными личностями, 
            долговременной памятью и развивающимися отношениями
          </p>
          <div className="flex gap-4 justify-center">
            <Link
              href="/characters"
              className="px-8 py-3 bg-primary text-primary-foreground rounded-lg font-medium hover:bg-primary/90 transition-colors"
            >
              Начать бесплатно
            </Link>
            <Link
              href="/marketplace"
              className="px-8 py-3 glass rounded-lg font-medium hover:bg-white/10 transition-colors"
            >
              Маркетплейс
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Features Grid */}
      <section className="container mx-auto px-4 py-20">
        <h2 className="text-3xl md:text-4xl font-bold text-center mb-12">
          Возможности платформы
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className="glass p-6 rounded-xl hover:bg-white/10 transition-colors"
            >
              <feature.icon className="w-12 h-12 text-primary mb-4" />
              <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
              <p className="text-muted-foreground">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-4 py-20 text-center">
        <div className="glass p-12 rounded-2xl max-w-4xl mx-auto">
          <h2 className="text-3xl md:text-4xl font-bold mb-4">
            Готовы начать?
          </h2>
          <p className="text-muted-foreground mb-8">
            Присоединяйтесь к тысячам пользователей, создающих уникальных AI-персонажей
          </p>
          <Link
            href="/register"
            className="inline-block px-8 py-3 bg-primary text-primary-foreground rounded-lg font-medium hover:bg-primary/90 transition-colors"
          >
            Создать аккаунт
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-border py-8">
        <div className="container mx-auto px-4 text-center text-muted-foreground">
          <p>&copy; 2024 AI Roleplay Platform. Все права защищены.</p>
        </div>
      </footer>
    </main>
  )
}
