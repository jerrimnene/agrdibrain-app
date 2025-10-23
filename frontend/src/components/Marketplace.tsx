"use client"

import { useState } from "react"
import { motion, AnimatePresence } from "framer-motion"
import { X, Users, TrendingUp, MessageCircle, MapPin, Calendar, Phone, Mail, Search, Filter, Plus } from "lucide-react"

interface MarketplaceListing {
  id: string
  type: "buying" | "selling"
  user: string
  crop: string
  quantity: number
  unit: string
  pricePerUnit: number
  location: string
  contact: {
    phone?: string
    email?: string
  }
  description: string
  postedDate: string
}

interface MarketplaceProps {
  onClose: () => void
  darkMode: boolean
}

export default function Marketplace({ onClose, darkMode }: MarketplaceProps) {
  const [activeTab, setActiveTab] = useState<"buying" | "selling" | "all">("all")
  const [searchQuery, setSearchQuery] = useState("")
  const [showAddListing, setShowAddListing] = useState(false)

  // Sample data - this would come from your backend
  const listings: MarketplaceListing[] = [
    {
      id: "1",
      type: "selling",
      user: "Tendai Moyo",
      crop: "Maize",
      quantity: 500,
      unit: "kg",
      pricePerUnit: 0.45,
      location: "Harare, Mbare",
      contact: { phone: "+263 77 123 4567" },
      description: "Grade A white maize, recently harvested",
      postedDate: "2025-10-20"
    },
    {
      id: "2",
      type: "buying",
      user: "Chipo Mukwashi",
      crop: "Tomatoes",
      quantity: 200,
      unit: "kg",
      pricePerUnit: 1.20,
      location: "Bulawayo",
      contact: { email: "chipo@email.com" },
      description: "Looking for fresh tomatoes for processing",
      postedDate: "2025-10-21"
    },
    {
      id: "3",
      type: "selling",
      user: "John Ndlovu",
      crop: "Potatoes",
      quantity: 1000,
      unit: "kg",
      pricePerUnit: 0.80,
      location: "Mutare",
      contact: { phone: "+263 71 234 5678", email: "john@farm.co.zw" },
      description: "High quality potatoes, suitable for export",
      postedDate: "2025-10-22"
    },
    {
      id: "4",
      type: "buying",
      user: "Grace Sibanda",
      crop: "Wheat",
      quantity: 2000,
      unit: "kg",
      pricePerUnit: 0.55,
      location: "Gweru",
      contact: { phone: "+263 78 345 6789" },
      description: "Need wheat for milling operation",
      postedDate: "2025-10-19"
    },
    {
      id: "5",
      type: "selling",
      user: "Peter Chiriga",
      crop: "Groundnuts",
      quantity: 300,
      unit: "kg",
      pricePerUnit: 2.50,
      location: "Masvingo",
      contact: { phone: "+263 77 456 7890" },
      description: "Organic groundnuts, no chemicals used",
      postedDate: "2025-10-21"
    }
  ]

  const filteredListings = listings.filter(listing => {
    const matchesTab = activeTab === "all" || listing.type === activeTab
    const matchesSearch = listing.crop.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         listing.location.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         listing.user.toLowerCase().includes(searchQuery.toLowerCase())
    return matchesTab && matchesSearch
  })

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    const now = new Date()
    const diffTime = Math.abs(now.getTime() - date.getTime())
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
    
    if (diffDays === 0) return "Today"
    if (diffDays === 1) return "Yesterday"
    if (diffDays < 7) return `${diffDays} days ago`
    return date.toLocaleDateString()
  }

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4"
        onClick={onClose}
      >
        <motion.div
          initial={{ scale: 0.95, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          exit={{ scale: 0.95, opacity: 0 }}
          onClick={(e) => e.stopPropagation()}
          className={`relative w-full max-w-6xl max-h-[90vh] rounded-2xl shadow-2xl overflow-hidden ${
            darkMode ? "bg-gray-900 text-gray-100" : "bg-white text-gray-900"
          }`}
        >
          {/* Header */}
          <div className={`sticky top-0 z-10 px-6 py-4 border-b ${
            darkMode ? "bg-gray-900 border-gray-800" : "bg-white border-gray-200"
          }`}>
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-3">
                <div className="p-2 bg-gradient-to-br from-emerald-500 to-teal-600 rounded-xl">
                  <Users size={24} className="text-white" />
                </div>
                <div>
                  <h2 className="text-2xl font-bold">Marketplace</h2>
                  <p className={`text-sm ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                    Connect buyers and sellers
                  </p>
                </div>
              </div>
              <button
                onClick={onClose}
                className={`p-2 rounded-lg transition-colors ${
                  darkMode ? "hover:bg-gray-800" : "hover:bg-gray-100"
                }`}
              >
                <X size={24} />
              </button>
            </div>

            {/* Tabs and Search */}
            <div className="flex flex-col md:flex-row gap-4 items-center justify-between">
              <div className={`flex gap-2 p-1 rounded-lg ${
                darkMode ? "bg-gray-800" : "bg-gray-100"
              }`}>
                <button
                  onClick={() => setActiveTab("all")}
                  className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                    activeTab === "all"
                      ? "bg-emerald-600 text-white shadow-md"
                      : darkMode ? "text-gray-400 hover:text-gray-200" : "text-gray-600 hover:text-gray-900"
                  }`}
                >
                  All Listings
                </button>
                <button
                  onClick={() => setActiveTab("buying")}
                  className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                    activeTab === "buying"
                      ? "bg-blue-600 text-white shadow-md"
                      : darkMode ? "text-gray-400 hover:text-gray-200" : "text-gray-600 hover:text-gray-900"
                  }`}
                >
                  Who's Buying
                </button>
                <button
                  onClick={() => setActiveTab("selling")}
                  className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                    activeTab === "selling"
                      ? "bg-emerald-600 text-white shadow-md"
                      : darkMode ? "text-gray-400 hover:text-gray-200" : "text-gray-600 hover:text-gray-900"
                  }`}
                >
                  Who's Selling
                </button>
              </div>

              <div className="flex gap-2 w-full md:w-auto">
                <div className={`flex items-center gap-2 flex-1 md:w-64 px-3 py-2 border rounded-lg ${
                  darkMode ? "bg-gray-800 border-gray-700" : "bg-white border-gray-300"
                }`}>
                  <Search size={18} className="text-gray-400" />
                  <input
                    type="text"
                    placeholder="Search crop, location..."
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    className={`flex-1 bg-transparent outline-none text-sm ${
                      darkMode ? "text-gray-100 placeholder-gray-500" : "text-gray-900 placeholder-gray-400"
                    }`}
                  />
                </div>
                <button
                  onClick={() => setShowAddListing(true)}
                  className="flex items-center gap-2 px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg font-medium transition-all"
                >
                  <Plus size={18} />
                  <span className="hidden md:inline">Post</span>
                </button>
              </div>
            </div>
          </div>

          {/* Listings */}
          <div className="overflow-y-auto max-h-[calc(90vh-180px)] p-6">
            {filteredListings.length === 0 ? (
              <div className="text-center py-20">
                <Users size={48} className="mx-auto text-gray-400 mb-4" />
                <p className={`text-lg ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                  No listings found
                </p>
              </div>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {filteredListings.map((listing) => (
                  <motion.div
                    key={listing.id}
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className={`p-5 rounded-xl border-2 transition-all hover:shadow-lg ${
                      listing.type === "buying"
                        ? darkMode
                          ? "border-blue-600/30 bg-blue-950/20 hover:border-blue-600/50"
                          : "border-blue-200 bg-blue-50 hover:border-blue-400"
                        : darkMode
                        ? "border-emerald-600/30 bg-emerald-950/20 hover:border-emerald-600/50"
                        : "border-emerald-200 bg-emerald-50 hover:border-emerald-400"
                    }`}
                  >
                    <div className="flex items-start justify-between mb-3">
                      <div className="flex items-center gap-3">
                        <div className={`w-12 h-12 rounded-full flex items-center justify-center text-white font-bold ${
                          listing.type === "buying" ? "bg-blue-600" : "bg-emerald-600"
                        }`}>
                          {listing.user.split(" ").map(n => n[0]).join("")}
                        </div>
                        <div>
                          <h3 className="font-semibold">{listing.user}</h3>
                          <p className={`text-xs ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                            {formatDate(listing.postedDate)}
                          </p>
                        </div>
                      </div>
                      <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
                        listing.type === "buying"
                          ? "bg-blue-600 text-white"
                          : "bg-emerald-600 text-white"
                      }`}>
                        {listing.type === "buying" ? "BUYING" : "SELLING"}
                      </span>
                    </div>

                    <div className="space-y-2 mb-4">
                      <div className="flex items-center justify-between">
                        <h4 className="text-xl font-bold">{listing.crop}</h4>
                        <div className="text-right">
                          <p className="text-2xl font-bold text-emerald-600">
                            ${listing.pricePerUnit.toFixed(2)}
                          </p>
                          <p className={`text-xs ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                            per {listing.unit}
                          </p>
                        </div>
                      </div>

                      <div className="flex items-center gap-2">
                        <TrendingUp size={16} className="text-gray-400" />
                        <span className={`text-sm ${darkMode ? "text-gray-300" : "text-gray-700"}`}>
                          {listing.quantity.toLocaleString()} {listing.unit}
                        </span>
                      </div>

                      <div className="flex items-center gap-2">
                        <MapPin size={16} className="text-gray-400" />
                        <span className={`text-sm ${darkMode ? "text-gray-300" : "text-gray-700"}`}>
                          {listing.location}
                        </span>
                      </div>
                    </div>

                    <p className={`text-sm mb-4 ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                      {listing.description}
                    </p>

                    <div className="flex flex-wrap gap-2">
                      {listing.contact.phone && (
                        <a
                          href={`tel:${listing.contact.phone}`}
                          className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-medium transition-all ${
                            darkMode
                              ? "bg-gray-800 hover:bg-gray-700 text-gray-200"
                              : "bg-white hover:bg-gray-100 text-gray-800 border border-gray-300"
                          }`}
                        >
                          <Phone size={14} />
                          <span>Call</span>
                        </a>
                      )}
                      {listing.contact.email && (
                        <a
                          href={`mailto:${listing.contact.email}`}
                          className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-medium transition-all ${
                            darkMode
                              ? "bg-gray-800 hover:bg-gray-700 text-gray-200"
                              : "bg-white hover:bg-gray-100 text-gray-800 border border-gray-300"
                          }`}
                        >
                          <Mail size={14} />
                          <span>Email</span>
                        </a>
                      )}
                      <button
                        className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-medium transition-all ${
                          listing.type === "buying"
                            ? "bg-blue-600 hover:bg-blue-700 text-white"
                            : "bg-emerald-600 hover:bg-emerald-700 text-white"
                        }`}
                      >
                        <MessageCircle size={14} />
                        <span>Message</span>
                      </button>
                    </div>
                  </motion.div>
                ))}
              </div>
            )}
          </div>

          {/* Add Listing Modal (placeholder) */}
          {showAddListing && (
            <div className="absolute inset-0 bg-black/50 flex items-center justify-center p-6">
              <div className={`p-6 rounded-xl max-w-md w-full ${
                darkMode ? "bg-gray-800" : "bg-white"
              }`}>
                <h3 className="text-xl font-bold mb-4">Post New Listing</h3>
                <p className={`mb-4 ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                  This feature will allow you to post your own buying or selling listings.
                </p>
                <button
                  onClick={() => setShowAddListing(false)}
                  className="w-full px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg font-medium transition-all"
                >
                  Close
                </button>
              </div>
            </div>
          )}
        </motion.div>
      </motion.div>
    </AnimatePresence>
  )
}
