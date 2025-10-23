"use client"

import { useState } from 'react'
import { MessageSquare, Plus, History, Settings, LogOut, ChevronLeft, Menu } from 'lucide-react'

interface Chat {
  id: string
  title: string
  timestamp: string
}

interface SidebarProps {
  onNewChat: () => void
  currentChatId?: string
  onSelectChat?: (chatId: string) => void
}

export default function Sidebar({ onNewChat, currentChatId, onSelectChat }: SidebarProps) {
  const [isCollapsed, setIsCollapsed] = useState(false)
  const [chats, setChats] = useState<Chat[]>([
    { id: '1', title: 'Tobacco fertilizer schedules', timestamp: 'Today' },
    { id: '2', title: 'Maize planting rainfall zones', timestamp: 'Yesterday' },
    { id: '3', title: 'Soil management techniques', timestamp: '2 days ago' },
  ])

  return (
    <>
      {/* Mobile toggle */}
      <button
        onClick={() => setIsCollapsed(!isCollapsed)}
        className="lg:hidden fixed top-4 left-4 z-50 p-2 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow"
      >
        <Menu size={20} />
      </button>

      {/* Sidebar */}
      <aside
        className={`fixed lg:relative inset-y-0 left-0 z-40 bg-white border-r border-gray-200 transition-all duration-300 flex flex-col ${
          isCollapsed ? '-translate-x-full lg:translate-x-0 lg:w-16' : 'w-72'
        }`}
      >
        {/* Header */}
        <div className="flex items-center justify-between p-4 border-b border-gray-200">
          {!isCollapsed && (
            <div className="flex items-center gap-2">
              <span className="text-2xl">🌾</span>
              <span className="font-bold text-lg bg-gradient-to-r from-green-700 to-green-600 bg-clip-text text-transparent">
                AgriBrain
              </span>
            </div>
          )}
          <button
            onClick={() => setIsCollapsed(!isCollapsed)}
            className="p-1.5 hover:bg-gray-100 rounded-lg transition-colors hidden lg:block"
          >
            <ChevronLeft size={18} className={`transition-transform ${isCollapsed ? 'rotate-180' : ''}`} />
          </button>
        </div>

        {/* New Chat Button */}
        <div className="p-3">
          <button
            onClick={onNewChat}
            className="w-full flex items-center gap-3 px-4 py-3 bg-green-600 hover:bg-green-700 text-white rounded-lg transition-colors font-medium shadow-sm hover:shadow-md"
          >
            <Plus size={20} />
            {!isCollapsed && <span>New Chat</span>}
          </button>
        </div>

        {/* Chat History */}
        <div className="flex-1 overflow-y-auto px-3 py-2">
          {!isCollapsed && (
            <>
              <div className="flex items-center gap-2 px-3 py-2 text-xs font-semibold text-gray-500 uppercase tracking-wider">
                <History size={14} />
                <span>Recent</span>
              </div>
              <div className="space-y-1">
                {chats.map((chat) => (
                  <button
                    key={chat.id}
                    onClick={() => onSelectChat?.(chat.id)}
                    className={`w-full flex items-start gap-3 px-3 py-2.5 rounded-lg transition-colors text-left group ${
                      currentChatId === chat.id
                        ? 'bg-green-50 text-green-900'
                        : 'hover:bg-gray-50 text-gray-700'
                    }`}
                  >
                    <MessageSquare size={16} className="mt-0.5 flex-shrink-0" />
                    <div className="flex-1 min-w-0">
                      <div className="text-sm font-medium truncate">{chat.title}</div>
                      <div className="text-xs text-gray-500">{chat.timestamp}</div>
                    </div>
                  </button>
                ))}
              </div>
            </>
          )}
        </div>

        {/* User Section */}
        <div className="border-t border-gray-200 p-3">
          {!isCollapsed ? (
            <div className="space-y-1">
              <button className="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-gray-50 transition-colors text-gray-700">
                <Settings size={18} />
                <span className="text-sm font-medium">Settings</span>
              </button>
              <button className="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-gray-50 transition-colors text-gray-700">
                <div className="w-8 h-8 rounded-full bg-green-600 flex items-center justify-center text-white text-sm font-semibold">
                  PM
                </div>
                <div className="flex-1 text-left">
                  <div className="text-sm font-medium">Providence M.</div>
                  <div className="text-xs text-gray-500">prov.mten...@gmail.com</div>
                </div>
              </button>
            </div>
          ) : (
            <button className="w-full flex justify-center p-2 hover:bg-gray-50 rounded-lg transition-colors">
              <div className="w-8 h-8 rounded-full bg-green-600 flex items-center justify-center text-white text-sm font-semibold">
                PM
              </div>
            </button>
          )}
        </div>
      </aside>

      {/* Overlay for mobile */}
      {!isCollapsed && (
        <div
          className="lg:hidden fixed inset-0 bg-black/20 backdrop-blur-sm z-30"
          onClick={() => setIsCollapsed(true)}
        />
      )}
    </>
  )
}
