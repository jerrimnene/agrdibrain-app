"use client"

import { useState, useEffect } from "react"
import { Calculator, TrendingUp, DollarSign, Droplet, MapPin, Building2, X } from "lucide-react"

interface ProfitResult {
  crop: string
  region?: string
  province?: string
  city?: string
  farm_size_ha: number
  irrigated?: boolean
  revenue: {
    per_ha: number
    total: number
  }
  costs: {
    per_ha: number
    total: number
    breakdown: Record<string, number>
  }
  profit: {
    gross_margin_per_ha: number
    gross_margin_total: number
    roi_percentage: number
  }
  currency: string
}

interface ProfitCalculatorProps {
  onClose: () => void
  darkMode: boolean
}

export default function ProfitCalculator({ onClose, darkMode }: ProfitCalculatorProps) {
  const [crops, setCrops] = useState<string[]>([])
  const [provinces, setProvinces] = useState<string[]>([])
  const [cities, setCities] = useState<string[]>([])
  
  const [selectedCrop, setSelectedCrop] = useState("")
  const [locationType, setLocationType] = useState<"province" | "city">("province")
  const [selectedLocation, setSelectedLocation] = useState("")
  const [farmSize, setFarmSize] = useState("10")
  const [irrigated, setIrrigated] = useState(false)
  
  const [result, setResult] = useState<ProfitResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  // Fetch available crops
  useEffect(() => {
    fetch("http://127.0.0.1:8001/crops")
      .then(res => res.json())
      .then(data => setCrops(data.crops))
      .catch(err => console.error("Failed to fetch crops:", err))
  }, [])

  // Fetch provinces
  useEffect(() => {
    fetch("http://127.0.0.1:8001/provinces")
      .then(res => res.json())
      .then(data => setProvinces(Object.keys(data.provinces)))
      .catch(err => console.error("Failed to fetch provinces:", err))
  }, [])

  // Fetch cities
  useEffect(() => {
    fetch("http://127.0.0.1:8001/cities")
      .then(res => res.json())
      .then(data => setCities(data.cities))
      .catch(err => console.error("Failed to fetch cities:", err))
  }, [])

  const handleCalculate = async () => {
    if (!selectedCrop || !selectedLocation || !farmSize) {
      setError("Please fill all fields")
      return
    }

    setLoading(true)
    setError("")

    try {
      let url = "http://127.0.0.1:8001"
      
      if (locationType === "province") {
        url += `/calculate-by-province?crop=${encodeURIComponent(selectedCrop)}&province=${encodeURIComponent(selectedLocation)}&farm_size=${farmSize}&irrigated=${irrigated}`
      } else {
        url += `/calculate-by-city?crop=${encodeURIComponent(selectedCrop)}&city=${encodeURIComponent(selectedLocation)}&farm_size=${farmSize}&irrigated=${irrigated}`
      }

      const res = await fetch(url)
      const data = await res.json()

      if (!res.ok) {
        throw new Error(data.detail || "Calculation failed")
      }

      setResult(data)
    } catch (err: any) {
      setError(err.message || "Failed to calculate")
    } finally {
      setLoading(false)
    }
  }

  const formatCurrency = (amount: number) => {
    return new Intl.NumberFormat("en-US", {
      style: "currency",
      currency: "USD",
      minimumFractionDigits: 2
    }).format(amount)
  }

  return (
    <div className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
      <div className={`w-full max-w-4xl max-h-[90vh] overflow-y-auto rounded-2xl shadow-2xl ${darkMode ? "bg-gray-900 text-gray-100" : "bg-white text-gray-900"}`}>
        {/* Header */}
        <div className="sticky top-0 z-10 flex items-center justify-between p-6 border-b backdrop-blur-lg bg-gradient-to-r from-emerald-600 to-teal-600 text-white">
          <div className="flex items-center gap-3">
            <Calculator size={28} />
            <div>
              <h2 className="text-2xl font-bold">Gross Profit Calculator</h2>
              <p className="text-sm text-emerald-100">Zimbabwe Crop Profitability Analysis</p>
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
          {/* Input Form */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Crop Selection */}
            <div>
              <label className="block text-sm font-semibold mb-2">Select Crop</label>
              <select
                value={selectedCrop}
                onChange={(e) => setSelectedCrop(e.target.value)}
                className={`w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-emerald-500 outline-none ${darkMode ? "bg-gray-800 border-gray-700" : "bg-white border-gray-300"}`}
              >
                <option value="">-- Choose Crop --</option>
                {crops.map(crop => (
                  <option key={crop} value={crop}>{crop}</option>
                ))}
              </select>
            </div>

            {/* Location Type */}
            <div>
              <label className="block text-sm font-semibold mb-2">Location Type</label>
              <div className="flex gap-2">
                <button
                  onClick={() => { setLocationType("province"); setSelectedLocation("") }}
                  className={`flex-1 px-4 py-3 rounded-lg font-medium transition ${locationType === "province" ? "bg-emerald-600 text-white" : darkMode ? "bg-gray-800 text-gray-300 hover:bg-gray-700" : "bg-gray-100 text-gray-700 hover:bg-gray-200"}`}
                >
                  <MapPin size={16} className="inline mr-1" />
                  Province
                </button>
                <button
                  onClick={() => { setLocationType("city"); setSelectedLocation("") }}
                  className={`flex-1 px-4 py-3 rounded-lg font-medium transition ${locationType === "city" ? "bg-emerald-600 text-white" : darkMode ? "bg-gray-800 text-gray-300 hover:bg-gray-700" : "bg-gray-100 text-gray-700 hover:bg-gray-200"}`}
                >
                  <Building2 size={16} className="inline mr-1" />
                  City
                </button>
              </div>
            </div>

            {/* Location Selection */}
            <div>
              <label className="block text-sm font-semibold mb-2">
                Select {locationType === "province" ? "Province" : "City"}
              </label>
              <select
                value={selectedLocation}
                onChange={(e) => setSelectedLocation(e.target.value)}
                className={`w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-emerald-500 outline-none ${darkMode ? "bg-gray-800 border-gray-700" : "bg-white border-gray-300"}`}
              >
                <option value="">-- Choose Location --</option>
                {(locationType === "province" ? provinces : cities).map(loc => (
                  <option key={loc} value={loc}>{loc}</option>
                ))}
              </select>
            </div>

            {/* Farm Size */}
            <div>
              <label className="block text-sm font-semibold mb-2">Farm Size (Hectares)</label>
              <input
                type="number"
                min="0.1"
                step="0.5"
                value={farmSize}
                onChange={(e) => setFarmSize(e.target.value)}
                className={`w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-emerald-500 outline-none ${darkMode ? "bg-gray-800 border-gray-700" : "bg-white border-gray-300"}`}
                placeholder="e.g., 10"
              />
            </div>

            {/* Irrigated Toggle */}
            <div className="md:col-span-2">
              <label className="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  checked={irrigated}
                  onChange={(e) => setIrrigated(e.target.checked)}
                  className="w-5 h-5 rounded border-gray-300 text-emerald-600 focus:ring-emerald-500"
                />
                <div className="flex items-center gap-2">
                  <Droplet size={18} className="text-blue-500" />
                  <span className="font-medium">Irrigated Farm</span>
                  <span className={`text-sm ${darkMode ? "text-gray-400" : "text-gray-500"}`}>(Rainfed by default)</span>
                </div>
              </label>
            </div>
          </div>

          {/* Calculate Button */}
          <button
            onClick={handleCalculate}
            disabled={loading}
            className="w-full py-4 bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-700 hover:to-teal-700 text-white font-bold rounded-xl transition disabled:opacity-50 shadow-lg"
          >
            {loading ? "Calculating..." : "Calculate Gross Profit"}
          </button>

          {/* Error */}
          {error && (
            <div className={`p-4 rounded-lg ${darkMode ? "bg-red-900 text-red-200" : "bg-red-100 text-red-800"}`}>
              ⚠️ {error}
            </div>
          )}

          {/* Results */}
          {result && (
            <div className="space-y-4">
              {/* Summary Cards */}
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className={`p-4 rounded-xl ${darkMode ? "bg-emerald-900/30 border border-emerald-700" : "bg-emerald-50 border border-emerald-200"}`}>
                  <div className="flex items-center gap-2 mb-2">
                    <DollarSign size={20} className="text-emerald-600" />
                    <span className="text-sm font-semibold text-emerald-600">Total Revenue</span>
                  </div>
                  <p className="text-2xl font-bold">{formatCurrency(result.revenue.total)}</p>
                  <p className={`text-xs mt-1 ${darkMode ? "text-gray-400" : "text-gray-500"}`}>{formatCurrency(result.revenue.per_ha)}/ha</p>
                </div>

                <div className={`p-4 rounded-xl ${darkMode ? "bg-red-900/30 border border-red-700" : "bg-red-50 border border-red-200"}`}>
                  <div className="flex items-center gap-2 mb-2">
                    <Calculator size={20} className="text-red-600" />
                    <span className="text-sm font-semibold text-red-600">Total Costs</span>
                  </div>
                  <p className="text-2xl font-bold">{formatCurrency(result.costs.total)}</p>
                  <p className={`text-xs mt-1 ${darkMode ? "text-gray-400" : "text-gray-500"}`}>{formatCurrency(result.costs.per_ha)}/ha</p>
                </div>

                <div className={`p-4 rounded-xl ${darkMode ? "bg-blue-900/30 border border-blue-700" : "bg-blue-50 border border-blue-200"}`}>
                  <div className="flex items-center gap-2 mb-2">
                    <TrendingUp size={20} className="text-blue-600" />
                    <span className="text-sm font-semibold text-blue-600">Gross Profit</span>
                  </div>
                  <p className={`text-2xl font-bold ${result.profit.gross_margin_total >= 0 ? "text-green-600" : "text-red-600"}`}>
                    {formatCurrency(result.profit.gross_margin_total)}
                  </p>
                  <p className={`text-xs mt-1 ${darkMode ? "text-gray-400" : "text-gray-500"}`}>ROI: {result.profit.roi_percentage.toFixed(1)}%</p>
                </div>
              </div>

              {/* Details */}
              <div className={`p-6 rounded-xl border ${darkMode ? "bg-gray-800 border-gray-700" : "bg-gray-50 border-gray-200"}`}>
                <h3 className="font-bold text-lg mb-4">Cost Breakdown</h3>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                  {Object.entries(result.costs.breakdown).map(([category, amount]) => (
                    <div key={category}>
                      <p className={`text-sm capitalize ${darkMode ? "text-gray-400" : "text-gray-500"}`}>{category.replace(/_/g, " ")}</p>
                      <p className="font-semibold">{formatCurrency(amount)}</p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Farm Info */}
              <div className={`p-4 rounded-lg text-center ${darkMode ? "bg-gray-800" : "bg-gray-50"}`}>
                <p className="text-sm">
                  <strong>{result.crop}</strong> in <strong>{result.province || result.city || result.region}</strong> • 
                  <strong className="ml-1">{result.farm_size_ha} ha</strong> 
                  {result.irrigated ? <span className="ml-1">• 💧 Irrigated</span> : <span className="ml-1">• 🌧️ Rainfed</span>}
                </p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
