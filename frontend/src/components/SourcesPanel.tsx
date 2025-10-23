"use client"

import { useState } from 'react'
import { FileText, ChevronRight, ChevronDown, ExternalLink, CheckCircle2 } from 'lucide-react'

interface Source {
  id: string
  title: string
  snippet: string
  confidence?: number
}

interface SourcesPanelProps {
  sources: Source[]
  isOpen: boolean
  onToggle: () => void
}

export default function SourcesPanel({ sources, isOpen, onToggle }: SourcesPanelProps) {
  const [expandedSources, setExpandedSources] = useState<Set<string>>(new Set())

  const toggleSource = (id: string) => {
    const newExpanded = new Set(expandedSources)
    if (newExpanded.has(id)) {
      newExpanded.delete(id)
    } else {
      newExpanded.add(id)
    }
    setExpandedSources(newExpanded)
  }

  if (!isOpen) {
    return (
      <button
        onClick={onToggle}
        className="fixed right-0 top-1/2 -translate-y-1/2 bg-white border border-l-0 border-gray-200 rounded-l-lg px-2 py-4 shadow-lg hover:shadow-xl transition-shadow z-30"
      >
        <div className="flex flex-col items-center gap-2 text-gray-600">
          <FileText size={18} />
          <span className="text-xs font-medium writing-mode-vertical">Sources</span>
        </div>
      </button>
    )
  }

  return (
    <aside className="fixed lg:relative right-0 top-0 h-screen w-80 lg:w-96 bg-white border-l border-gray-200 flex flex-col z-40 shadow-2xl lg:shadow-none animate-slide-in">
      {/* Header */}
      <div className="flex items-center justify-between p-4 border-b border-gray-200">
        <div className="flex items-center gap-2">
          <FileText size={20} className="text-green-600" />
          <h2 className="font-semibold text-gray-900">Sources</h2>
          <span className="px-2 py-0.5 bg-green-50 text-green-700 text-xs font-medium rounded-full">
            {sources.length}
          </span>
        </div>
        <button
          onClick={onToggle}
          className="p-1.5 hover:bg-gray-100 rounded-lg transition-colors"
        >
          <ChevronRight size={18} />
        </button>
      </div>

      {/* Sources List */}
      <div className="flex-1 overflow-y-auto p-4">
        {sources.length === 0 ? (
          <div className="text-center py-12 text-gray-500">
            <FileText size={48} className="mx-auto mb-3 opacity-30" />
            <p className="text-sm">No sources yet</p>
            <p className="text-xs mt-1">Ask a question to see sources</p>
          </div>
        ) : (
          <div className="space-y-3">
            {sources.map((source) => (
              <div
                key={source.id}
                className="bg-gray-50 rounded-lg border border-gray-200 overflow-hidden hover:border-green-300 transition-colors"
              >
                {/* Source Header */}
                <button
                  onClick={() => toggleSource(source.id)}
                  className="w-full flex items-start gap-3 p-3 text-left hover:bg-gray-100 transition-colors"
                >
                  <div className="flex-shrink-0 mt-0.5">
                    {expandedSources.has(source.id) ? (
                      <ChevronDown size={16} className="text-gray-600" />
                    ) : (
                      <ChevronRight size={16} className="text-gray-600" />
                    )}
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-start justify-between gap-2">
                      <h3 className="text-sm font-medium text-gray-900 line-clamp-2">
                        {source.title}
                      </h3>
                      {source.confidence && (
                        <div className="flex items-center gap-1 flex-shrink-0">
                          <div className="w-16 h-1.5 bg-gray-200 rounded-full overflow-hidden">
                            <div
                              className={`h-full rounded-full ${
                                source.confidence >= 80
                                  ? 'bg-green-500'
                                  : source.confidence >= 60
                                  ? 'bg-yellow-500'
                                  : 'bg-orange-500'
                              }`}
                              style={{ width: `${source.confidence}%` }}
                            />
                          </div>
                          <span className="text-xs font-medium text-gray-600">
                            {source.confidence}%
                          </span>
                        </div>
                      )}
                    </div>
                  </div>
                </button>

                {/* Expanded Content */}
                {expandedSources.has(source.id) && (
                  <div className="px-3 pb-3 pt-0 border-t border-gray-200 bg-white">
                    <p className="text-sm text-gray-700 leading-relaxed mt-2 mb-3">
                      {source.snippet}
                    </p>
                    <button className="flex items-center gap-2 text-xs text-green-600 hover:text-green-700 font-medium transition-colors">
                      <ExternalLink size={14} />
                      <span>View document</span>
                    </button>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Footer */}
      {sources.length > 0 && (
        <div className="border-t border-gray-200 p-4 bg-green-50">
          <div className="flex items-start gap-2 text-sm">
            <CheckCircle2 size={16} className="text-green-600 flex-shrink-0 mt-0.5" />
            <p className="text-gray-700">
              <span className="font-semibold text-green-700">Evidence-based:</span> All answers
              are derived from Zimbabwe agricultural research documents.
            </p>
          </div>
        </div>
      )}
    </aside>
  )
}
