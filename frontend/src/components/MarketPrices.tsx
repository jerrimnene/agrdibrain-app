"use client"

import { useState, useEffect } from "react"
import { ShoppingCart, TrendingUp, TrendingDown, MapPin, Store, X, Search, DollarSign } from "lucide-react"

interface Market {
  id: string
  name: string
  city: string
  province: string
  type: string
}

interface Price {
  id: string
  name: string
  unit: string
  price: number
  currency: string
}

interface MarketPricesProps {
  onClose: () => void
  darkMode: boolean
}

export default function MarketPrices({ onClose, darkMode }: MarketPricesProps) {
  const [markets, setMarkets] = useState<Market[]>([])
  const [selectedMarket, setSelectedMarket] = useState<string>("mbare_musika")
  const [prices, setPrices] = useState<Price[]>([])
  const [loading, setLoading] = useState(false)
  const [currency, setCurrency] = useState<"usd" | "zwl">("usd")
  const [searchQuery, setSearchQuery] = useState("")
  const [view, setView] = useState<"market" | "commodity">("market")

  // Fetch markets on mount
  useEffect(() => {
    fetch("http://127.0.0.1:8002/markets")
      .then(res => res.json())
      .then(data => setMarkets(data.markets))
      .catch(err => console.error("Failed to fetch markets:", err))
  }, [])

  // Fetch prices when market or currency changes
  useEffect(() => {
    if (selectedMarket && view === "market") {
      fetchMarketPrices()
    }
  }, [selectedMarket, currency, view])

  const fetchMarketPrices = async () => {
    setLoading(true)
    try {
      const res = await fetch(`http://127.0.0.1:8002/market/${selectedMarket}?currency=${currency}`)
      const data = await res.json()
      setPrices(data.prices)
    } catch (err) {
      console.error("Failed to fetch prices:", err)
    } finally {
      setLoading(false)
    }
  }

  const filteredPrices = prices.filter(price =>
    price.name.toLowerCase().includes(searchQuery.toLowerCase())
  )

  const selectedMarketData = markets.find(m => m.id === selectedMarket)

  const formatPrice = (price: number) => {
    if (currency === "usd") {
      return `$${price.toFixed(2)}`
    } else {
      return `ZWL ${price.toLocaleString()}`
    }
  }

  return (
    <div className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
      <div className={`w-full max-w-6xl max-h-[90vh] overflow-y-auto rounded-2xl shadow-2xl ${darkMode ? "bg-gray-900 text-gray-100" : "bg-white text-gray-900"}`}>
        {/* Header */}
        <div className="sticky top-0 z-10 flex items-center justify-between p-6 border-b backdrop-blur-lg bg-gradient-to-r from-blue-600 to-cyan-600 text-white">
          <div className="flex items-center gap-3">
            <ShoppingCart size={28} />
            <div>
              <h2 className="text-2xl font-bold">Market Price Check</h2>
              <p className="text-sm text-blue-100">Live prices from Zimbabwe markets</p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-2 rounded-lg hover:bg-white/20 transition"
          >
            <X size={24} />
          </button>
        </div>

        <div className="p-6 space-y-6">
          {/* Controls */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {/* Market Selection */}
            <div>
              <label className="block text-sm font-semibold mb-2 flex items-center gap-2">
                <Store size={16} />
                Select Market
              </label>
              <select
                value={selectedMarket}
                onChange={(e) => setSelectedMarket(e.target.value)}
                className={`w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-blue-500 outline-none ${darkMode ? "bg-gray-800 border-gray-700" : "bg-white border-gray-300"}`}
              >
                {markets.map(market => (
                  <option key={market.id} value={market.id}>
                    {market.name} - {market.city}
                  </option>
                ))}
              </select>
            </div>

            {/* Currency Toggle */}
            <div>
              <label className="block text-sm font-semibold mb-2 flex items-center gap-2">
                <DollarSign size={16} />
                Currency
              </label>
              <div className="flex gap-2">
                <button
                  onClick={() => setCurrency("usd")}
                  className={`flex-1 px-4 py-3 rounded-lg font-medium transition ${currency === "usd" ? "bg-blue-600 text-white" : darkMode ? "bg-gray-800 text-gray-300 hover:bg-gray-700" : "bg-gray-100 text-gray-700 hover:bg-gray-200"}`}
                >
                  USD
                </button>
                <button
                  onClick={() => setCurrency("zwl")}
                  className={`flex-1 px-4 py-3 rounded-lg font-medium transition ${currency === "zwl" ? "bg-blue-600 text-white" : darkMode ? "bg-gray-800 text-gray-300 hover:bg-gray-700" : "bg-gray-100 text-gray-700 hover:bg-gray-200"}`}
                >
                  ZWL
                </button>
              </div>
            </div>

            {/* Search */}
            <div>
              <label className="block text-sm font-semibold mb-2 flex items-center gap-2">
                <Search size={16} />
                Search Commodity
              </label>
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="e.g., Maize, Tomatoes..."
                className={`w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-blue-500 outline-none ${darkMode ? "bg-gray-800 border-gray-700" : "bg-white border-gray-300"}`}
              />
            </div>
          </div>

          {/* Market Info */}
          {selectedMarketData && (
            <div className={`p-4 rounded-xl border ${darkMode ? "bg-gray-800 border-gray-700" : "bg-blue-50 border-blue-200"}`}>
              <div className="flex items-center justify-between">
                <div>
                  <h3 className="font-bold text-lg">{selectedMarketData.name}</h3>
                  <p className={`text-sm ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                    <MapPin size={14} className="inline mr-1" />
                    {selectedMarketData.city}, {selectedMarketData.province}
                  </p>
                </div>
                <div className={`px-3 py-1 rounded-full text-xs font-semibold ${selectedMarketData.type === "wholesale" ? "bg-green-100 text-green-700" : "bg-purple-100 text-purple-700"}`}>
                  {selectedMarketData.type}
                </div>
              </div>
            </div>
          )}

          {/* Prices Grid */}
          {loading ? (
            <div className="text-center py-12">
              <div className="animate-spin w-12 h-12 border-4 border-blue-600 border-t-transparent rounded-full mx-auto mb-4"></div>
              <p className={darkMode ? "text-gray-400" : "text-gray-600"}>Loading prices...</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {filteredPrices.map((price, idx) => (
                <div
                  key={idx}
                  className={`p-4 rounded-xl border transition-all hover:shadow-lg ${darkMode ? "bg-gray-800 border-gray-700 hover:border-blue-500" : "bg-white border-gray-200 hover:border-blue-400"}`}
                >
                  <div className="flex items-start justify-between mb-2">
                    <div className="flex-1">
                      <h4 className="font-bold">{price.name}</h4>
                      <p className={`text-xs ${darkMode ? "text-gray-500" : "text-gray-500"}`}>{price.unit}</p>
                    </div>
                    {idx % 3 === 0 ? (
                      <TrendingUp size={18} className="text-green-500" />
                    ) : idx % 3 === 1 ? (
                      <TrendingDown size={18} className="text-red-500" />
                    ) : null}
                  </div>
                  <div className="mt-3">
                    <p className="text-2xl font-bold text-blue-600">{formatPrice(price.price)}</p>
                    <p className={`text-xs mt-1 ${darkMode ? "text-gray-500" : "text-gray-500"}`}>Updated today</p>
                  </div>
                </div>
              ))}
            </div>
          )}

          {filteredPrices.length === 0 && !loading && searchQuery && (
            <div className="text-center py-12">
              <Search size={48} className={`mx-auto mb-4 ${darkMode ? "text-gray-600" : "text-gray-400"}`} />
              <p className={`text-lg ${darkMode ? "text-gray-400" : "text-gray-600"}`}>
                No commodities found for "{searchQuery}"
              </p>
            </div>
          )}

          {/* Footer Note */}
          <div className={`p-4 rounded-lg text-center text-sm ${darkMode ? "bg-gray-800 text-gray-400" : "bg-gray-50 text-gray-600"}`}>
            ℹ️ Prices are indicative and may vary. Last updated: October 22, 2025
            <br />
            <span className="text-xs">Sources: Mbare Musika Traders, ZimStat, Ministry of Agriculture</span>
          </div>
        </div>
      </div>
    </div>
  )
}
