"use client"

import { useState, useEffect, useRef } from "react"
import { motion, AnimatePresence } from "framer-motion"
import ReactMarkdown from "react-markdown"
import remarkGfm from "remark-gfm"
import {
  Loader2,
  Send,
  Plus,
  MessageSquare,
  Settings,
  User,
  History,
  BookOpen,
  Copy,
  Check,
  Moon,
  Sun,
  Menu,
  X,
  Sparkles,
  FileText,
  ExternalLink,
  Globe,
  Calculator,
  Wrench,
  ShoppingCart,
  Users
} from "lucide-react"
import ProfitCalculator from "@/components/ProfitCalculator"
import MarketPrices from "@/components/MarketPrices"
import Marketplace from "@/components/Marketplace"

interface Source {
  number: number
  type: "web" | "document"
  title?: string
  url?: string
  domain?: string
  document?: string
}

interface Message {
  role: "user" | "assistant"
  content: string
  sources?: Source[]
  timestamp: string
}

interface Chat {
  id: string
  title: string
  messages: Message[]
  timestamp: string
}

export default function AgriBrain() {
  const [query, setQuery] = useState("")
  const [messages, setMessages] = useState<Message[]>([])
  const [loading, setLoading] = useState(false)
  const [chats, setChats] = useState<Chat[]>([])
  const [currentChatId, setCurrentChatId] = useState<string | null>(null)
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null)
  const [darkMode, setDarkMode] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [showCalculator, setShowCalculator] = useState(false)
  const [showMarketPrices, setShowMarketPrices] = useState(false)
  const [showMarketplace, setShowMarketplace] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const textareaRef = useRef<HTMLTextAreaElement>(null)

  useEffect(() => {
    const saved = localStorage.getItem("agribrain_chats")
    if (saved) {
      const parsed = JSON.parse(saved)
      setChats(parsed)
    }
  }, [])

  useEffect(() => {
    if (chats.length > 0) {
      localStorage.setItem("agribrain_chats", JSON.stringify(chats))
    }
  }, [chats])

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto"
      textareaRef.current.style.height = Math.min(textareaRef.current.scrollHeight, 200) + "px"
    }
  }, [query])

  const startNewChat = () => {
    setMessages([])
    setCurrentChatId(null)
    setQuery("")
  }

  const loadChat = (chatId: string) => {
    const chat = chats.find(c => c.id === chatId)
    if (chat) {
      setMessages(chat.messages)
      setCurrentChatId(chatId)
    }
  }

  const saveCurrentChat = (newMessages: Message[]) => {
    const chatTitle = newMessages[0]?.content.slice(0, 50) || "New conversation"
    const timestamp = new Date().toISOString()

    if (currentChatId) {
      setChats(prev =>
        prev.map(chat =>
          chat.id === currentChatId
            ? { ...chat, messages: newMessages, timestamp }
            : chat
        )
      )
    } else {
      const newChatId = Date.now().toString()
      const newChat: Chat = {
        id: newChatId,
        title: chatTitle,
        messages: newMessages,
        timestamp
      }
      setChats(prev => [newChat, ...prev])
      setCurrentChatId(newChatId)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!query.trim() || loading) return

    const userMessage: Message = {
      role: "user",
      content: query,
      timestamp: new Date().toISOString()
    }

    const updatedMessages = [...messages, userMessage]
    setMessages(updatedMessages)
    setQuery("")
    setLoading(true)

    try {
      const res = await fetch("http://127.0.0.1:8000/query?q=" + encodeURIComponent(query))
      const data = await res.json()

      if (data.error) {
        throw new Error(data.error)
      }

      const result = data.results?.[0]
      const answer = result?.answer || "⚠️ No evidence-backed answer found."
      const sources = result?.sources || []

      const assistantMessage: Message = {
        role: "assistant",
        content: answer,
        sources: sources,
        timestamp: new Date().toISOString()
      }

      const finalMessages = [...updatedMessages, assistantMessage]
      setMessages(finalMessages)
      saveCurrentChat(finalMessages)
    } catch (error) {
      const errorMessage: Message = {
        role: "assistant",
        content: "⚠️ Error connecting to AgriBrain Evidence Engine. Make sure the backend is running on port 8000.",
        timestamp: new Date().toISOString()
      }
      const finalMessages = [...updatedMessages, errorMessage]
      setMessages(finalMessages)
    } finally {
      setLoading(false)
    }
  }

  const copyToClipboard = (text: string, index: number) => {
    navigator.clipboard.writeText(text)
    setCopiedIndex(index)
    setTimeout(() => setCopiedIndex(null), 2000)
  }

  const suggestedPrompts = [
    "What are the best maize varieties for Zone IIa?",
    "How do I manage tobacco fertilizer schedules?",
    "What is the optimal soil pH for wheat cultivation?",
    "Tell me about rainfall patterns in Mashonaland"
  ]

  return (
    <div className={"flex h-screen transition-colors duration-300 " + (darkMode ? "bg-gray-950 text-gray-100" : "bg-gradient-to-br from-gray-50 via-white to-gray-100 text-gray-900")}>
      <AnimatePresence>
        {sidebarOpen && (
          <motion.aside
            initial={{ x: -300 }}
            animate={{ x: 0 }}
            exit={{ x: -300 }}
            className="w-72 bg-gray-900/95 border-gray-800 text-white flex flex-col border-r backdrop-blur-lg z-20"
          >
            <div className="p-5 border-b border-gray-800">
              <div className="flex items-center gap-3 mb-4">
                <span className="text-3xl">🌾</span>
                <div>
                  <h2 className="font-bold text-lg tracking-tight">AgriBrain</h2>
                  <p className="text-xs text-gray-400">Evidence Intelligence</p>
                </div>
              </div>
              <button
                onClick={startNewChat}
                className="w-full flex items-center justify-center gap-2 px-4 py-3 bg-emerald-600 hover:bg-emerald-700 rounded-xl font-semibold transition-all shadow-md"
              >
                <Plus size={20} />
                <span>New Chat</span>
              </button>
            </div>

            <div className="flex-1 overflow-y-auto p-4 space-y-6">
              <section>
                <div className="flex items-center gap-2 mb-3 text-xs font-semibold text-gray-400 uppercase">
                  <History size={14} />
                  <span>Recent Chats</span>
                </div>
                <div className="space-y-1">
                  {chats.slice(0, 10).map((chat) => (
                    <button
                      key={chat.id}
                      onClick={() => loadChat(chat.id)}
                      className={"w-full flex items-start gap-2 px-3 py-2 rounded-lg hover:bg-gray-800/70 transition-all text-left text-sm " + (currentChatId === chat.id ? "bg-gray-800" : "")}
                    >
                      <MessageSquare size={16} className="text-gray-400 mt-0.5" />
                      <span className="text-gray-300 truncate">{chat.title}</span>
                    </button>
                  ))}
                  {chats.length === 0 && (
                    <p className="text-gray-500 text-sm px-3 py-2">No chat history yet</p>
                  )}
                </div>
              </section>

              <section className="border-t border-gray-800 pt-4">
                <div className="flex items-center gap-2 mb-3 text-xs font-semibold text-gray-400 uppercase">
                  <Wrench size={14} />
                  <span>Tools</span>
                </div>
                <div className="space-y-2">
                  <button 
                    onClick={() => setShowCalculator(true)}
                    className="w-full flex items-center gap-2 px-3 py-2 rounded-lg bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-700 hover:to-teal-700 text-white text-sm font-medium transition-all shadow-md"
                  >
                    <Calculator size={16} />
                    <span>Gross Profit Calculator</span>
                  </button>
                  <button 
                    onClick={() => setShowMarketPrices(true)}
                    className="w-full flex items-center gap-2 px-3 py-2 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 text-white text-sm font-medium transition-all shadow-md"
                  >
                    <ShoppingCart size={16} />
                    <span>Market Price Check</span>
                  </button>
                  <button 
                    onClick={() => setShowMarketplace(true)}
                    className="w-full flex items-center gap-2 px-3 py-2 rounded-lg bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white text-sm font-medium transition-all shadow-md"
                  >
                    <Users size={16} />
                    <span>Marketplace</span>
                  </button>
                </div>
              </section>

              <section className="border-t border-gray-800 pt-4">
                <div className="flex items-center gap-2 mb-3 text-xs font-semibold text-gray-400 uppercase">
                  <BookOpen size={14} />
                  <span>Resources</span>
                </div>
                <div className="space-y-1">
                  <button className="w-full px-3 py-2 rounded-lg hover:bg-gray-800/70 text-left text-sm text-gray-300 transition-all">
                    📚 Documentation
                  </button>
                  <button className="w-full px-3 py-2 rounded-lg hover:bg-gray-800/70 text-left text-sm text-gray-300 transition-all">
                    🇿🇼 Zimbabwe Agriculture
                  </button>
                  <button className="w-full px-3 py-2 rounded-lg hover:bg-gray-800/70 text-left text-sm text-gray-300 transition-all">
                    📊 Data Sources
                  </button>
                </div>
              </section>
            </div>

            <div className="border-t border-gray-800 p-4 space-y-2">
              <button
                onClick={() => setDarkMode(!darkMode)}
                className="w-full flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-gray-800 transition-all"
              >
                {darkMode ? <Sun size={18} className="text-gray-400" /> : <Moon size={18} className="text-gray-400" />}
                <span className="text-sm">{darkMode ? "Light Mode" : "Dark Mode"}</span>
              </button>
              <button className="w-full flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-gray-800 transition-all">
                <Settings size={18} className="text-gray-400" />
                <span className="text-sm">Settings</span>
              </button>
              <button className="w-full flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-gray-800 transition-all">
                <div className="w-9 h-9 rounded-full bg-emerald-600 flex items-center justify-center text-white font-bold text-sm">
                  PM
                </div>
                <div className="flex-1 text-left">
                  <p className="text-sm font-semibold">Providence M.</p>
                  <p className="text-xs text-gray-400">Free Plan</p>
                </div>
              </button>
            </div>
          </motion.aside>
        )}
      </AnimatePresence>

      <main className="flex-1 flex flex-col relative">
        <div className={"sticky top-0 z-10 backdrop-blur-md px-6 py-4 flex items-center justify-between border-b " + (darkMode ? "bg-gray-950/90 border-gray-800" : "bg-white/90 border-gray-200")}>
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className={"p-2 rounded-lg transition-all " + (darkMode ? "hover:bg-gray-800" : "hover:bg-gray-100")}
          >
            {sidebarOpen ? <X size={20} /> : <Menu size={20} />}
          </button>
          <div className="flex items-center gap-2">
            <Sparkles size={18} className="text-emerald-600" />
            <span className="font-semibold">Evidence-Backed AI</span>
          </div>
        </div>

        <div className="flex-1 overflow-y-auto px-6 py-10 space-y-8 max-w-4xl mx-auto w-full">
          <AnimatePresence>
            {messages.length === 0 && !loading ? (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="text-center mt-24"
              >
                <span className="text-7xl mb-6 block">🌾</span>
                <h1 className="text-4xl font-bold mb-3">Welcome to AgriBrain</h1>
                <p className={"text-lg mb-8 " + (darkMode ? "text-gray-400" : "text-gray-600")}>
                  Zimbabwe's Evidence-Based Agricultural Intelligence System
                </p>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-3 max-w-2xl mx-auto mt-8">
                  {suggestedPrompts.map((prompt, i) => (
                    <button
                      key={i}
                      onClick={() => setQuery(prompt)}
                      className={"p-4 rounded-xl text-left transition-all shadow-sm hover:shadow-md border " + (darkMode ? "bg-gray-800 hover:bg-gray-700 border-gray-700" : "bg-white hover:bg-gray-50 border-gray-200")}
                    >
                      <p className="text-sm">{prompt}</p>
                    </button>
                  ))}
                </div>
              </motion.div>
            ) : (
              <>
                {messages.map((msg, idx) => (
                  <motion.div
                    key={idx}
                    initial={{ opacity: 0, x: msg.role === "user" ? -30 : 30 }}
                    animate={{ opacity: 1, x: 0 }}
                    className="flex gap-4"
                  >
                    <div className={"w-10 h-10 rounded-full text-white flex items-center justify-center flex-shrink-0 " + (msg.role === "user" ? "bg-emerald-600" : darkMode ? "bg-gray-800" : "bg-gray-900")}>
                      {msg.role === "user" ? <User size={18} /> : <span className="font-bold text-sm">AI</span>}
                    </div>
                    <div className="flex-1">
                      <div className={"rounded-2xl p-5 border relative group " + (msg.role === "user" ? darkMode ? "bg-gray-800 border-gray-700" : "bg-gray-50 border-gray-200" : darkMode ? "bg-gray-900 border-gray-800 shadow-md" : "bg-white border-gray-200 shadow-md")}>
                        {msg.role === "assistant" ? (
                          <div className="prose prose-sm max-w-none dark:prose-invert">
                            <ReactMarkdown remarkPlugins={[remarkGfm]}>{msg.content}</ReactMarkdown>
                          </div>
                        ) : (
                          <p className={darkMode ? "text-gray-200" : "text-gray-800"}>{msg.content}</p>
                        )}

                        {msg.role === "assistant" && (
                          <button
                            className={"absolute top-3 right-3 p-2 opacity-0 group-hover:opacity-100 transition " + (darkMode ? "text-gray-500 hover:text-gray-300" : "text-gray-400 hover:text-gray-700")}
                            onClick={() => copyToClipboard(msg.content, idx)}
                          >
                            {copiedIndex === idx ? <Check size={16} /> : <Copy size={16} />}
                          </button>
                        )}
                      </div>

                      {msg.sources && msg.sources.length > 0 && (
                        <div className="mt-4 space-y-2">
                          <p className={"text-xs font-semibold uppercase tracking-wide " + (darkMode ? "text-gray-500" : "text-gray-500")}>
                            Sources ({msg.sources.length})
                          </p>
                          <div className="flex flex-wrap gap-2">
                            {msg.sources.map((source, i) => (
                              source.type === "web" ? (
                                <a
                                  key={i}
                                  href={source.url}
                                  target="_blank"
                                  rel="noopener noreferrer"
                                  className={"flex items-center gap-2 px-3 py-2 rounded-lg text-xs border transition-all hover:scale-105 hover:shadow-md " + (darkMode ? "bg-gray-800 border-gray-700 text-gray-300 hover:bg-gray-700" : "bg-white border-gray-200 text-gray-700 hover:bg-gray-50")}
                                  title={source.url}
                                >
                                  <Globe size={14} className="text-emerald-600 flex-shrink-0" />
                                  <div className="flex-1 min-w-0">
                                    <p className="font-medium truncate">{source.title}</p>
                                    <p className={"text-[10px] truncate " + (darkMode ? "text-gray-500" : "text-gray-500")}>{source.domain}</p>
                                  </div>
                                  <ExternalLink size={12} className={darkMode ? "text-gray-500" : "text-gray-400"} />
                                </a>
                              ) : (
                                <div
                                  key={i}
                                  className={"flex items-center gap-2 px-3 py-2 rounded-lg text-xs border " + (darkMode ? "bg-gray-800 border-gray-700 text-gray-400" : "bg-gray-50 border-gray-200 text-gray-600")}
                                >
                                  <FileText size={12} className="flex-shrink-0" />
                                  <span className="truncate">{source.document}</span>
                                </div>
                              )
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  </motion.div>
                ))}
              </>
            )}
          </AnimatePresence>

          {loading && (
            <div className="flex gap-4 items-center">
              <div className={"w-10 h-10 rounded-full text-white flex items-center justify-center " + (darkMode ? "bg-gray-800" : "bg-gray-900")}>
                <Loader2 className="animate-spin" size={18} />
              </div>
              <p className={"text-sm " + (darkMode ? "text-gray-400" : "text-gray-500")}>
                Analyzing evidence from Zimbabwe agricultural documents...
              </p>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        <div className={"sticky bottom-0 w-full backdrop-blur-md px-6 py-4 border-t " + (darkMode ? "bg-gray-950/90 border-gray-800" : "bg-white/90 border-gray-200")}>
          <form onSubmit={handleSubmit} className="relative max-w-4xl mx-auto">
            <textarea
              ref={textareaRef}
              rows={1}
              placeholder="Ask about Zimbabwean farming, policies, or crops..."
              className={"w-full resize-none border rounded-2xl px-5 py-4 pr-14 text-base outline-none focus:ring-4 focus:ring-emerald-100 transition-all " + (darkMode ? "border-gray-700 bg-gray-900 text-gray-100 focus:border-emerald-500" : "border-gray-300 bg-white text-gray-900 focus:border-emerald-500")}
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && !e.shiftKey) {
                  e.preventDefault()
                  handleSubmit(e)
                }
              }}
            />
            <button
              type="submit"
              disabled={loading || !query.trim()}
              className="absolute right-3 bottom-3 p-3 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl transition disabled:opacity-40 disabled:cursor-not-allowed"
            >
              {loading ? <Loader2 className="animate-spin" size={20} /> : <Send size={20} />}
            </button>
          </form>
          <div className="flex items-center justify-between mt-2 max-w-4xl mx-auto">
            <p className={"text-xs " + (darkMode ? "text-gray-500" : "text-gray-500")}>
              Press Enter to send • Shift+Enter for new line
            </p>
            <p className={"text-xs " + (darkMode ? "text-gray-600" : "text-gray-400")}>
              Powered by Ollama + Mistral
            </p>
          </div>
        </div>
      </main>

      {/* Profit Calculator Modal */}
      {showCalculator && (
        <ProfitCalculator 
          onClose={() => setShowCalculator(false)}
          darkMode={darkMode}
        />
      )}

      {/* Market Prices Modal */}
      {showMarketPrices && (
        <MarketPrices 
          onClose={() => setShowMarketPrices(false)}
          darkMode={darkMode}
        />
      )}

      {/* Marketplace Modal */}
      {showMarketplace && (
        <Marketplace 
          onClose={() => setShowMarketplace(false)}
          darkMode={darkMode}
        />
      )}
    </div>
  )
}
