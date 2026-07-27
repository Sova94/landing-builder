import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['cyrillic', 'latin'] })

export const metadata: Metadata = {
  title: 'AI Roleplay Platform - Платформа Ролевых Игр с ИИ',
  description: 'Создавайте интеллектуальных AI-персонажей с реалистичными личностями, памятью и эмоциями',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="ru" suppressHydrationWarning>
      <body className={inter.className}>{children}</body>
    </html>
  )
}
