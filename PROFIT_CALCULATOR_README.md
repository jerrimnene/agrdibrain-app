# Zimbabwe Crop Profit Calculator System

A comprehensive profit calculation and supplier recommendation system for Zimbabwean farmers, integrated into the AgriBrain platform.

## 🎯 Features

### 1. **Crop Profitability Calculations**
- Calculate gross margins, ROI, and break-even points
- Support for major Zimbabwe crops:
  - Maize
  - Tobacco (Flue-cured)
  - Cotton
  - Wheat
  - Soybean
- Region-specific yield data
- Detailed cost breakdowns (seed, fertilizer, chemicals, labor, fuel, transport)
- Per-hectare and total farm calculations

### 2. **Supplier Directory**
- 10+ agricultural input suppliers across Zimbabwe
- Product catalogs with pricing
- Contact information and locations
- Delivery and credit facility indicators
- Filter by crop, region, and input type

### 3. **Crop Comparison**
- Compare profitability of multiple crops side-by-side
- Region-specific recommendations
- Best crop suggestions based on gross margin

### 4. **Interactive Web Interface**
- Modern React-based UI with Framer Motion animations
- Tab-based navigation (Chat + Calculator)
- Dynamic form with cascading dropdowns
- Real-time calculations
- Responsive design for mobile and desktop

## 📁 Project Structure

```
zim_ai_factory/
├── backend/
│   ├── data/
│   │   ├── crop_profitability.json    # Crop data (costs, yields, prices)
│   │   └── suppliers.json              # Supplier directory
│   ├── profit_calculator.py            # Core calculation engine
│   └── test_profit_calculator.py       # Test suite
│
└── agribrain-dashboard/
    ├── backend/
    │   └── api_server.py               # FastAPI server with calculator endpoints
    └── src/
        ├── app/
        │   └── page.tsx                # Main dashboard with tabs
        └── components/
            └── ProfitCalculator.tsx    # Profit calculator UI component
```

## 🚀 Getting Started

### 1. Test the Calculator Engine

First, verify that the profit calculator works:

```bash
cd /Users/providencemtendereki/zim_ai_factory
python backend/test_profit_calculator.py
```

Expected output:
```
🌾 Zimbabwe Crop Profit Calculator - Test Suite

============================================================
TEST 1: Basic Maize Profit Calculation
============================================================
✅ Maize profit calculation successful!
   Gross Margin: $8,250.00
   ROI: 75.0%

...

✅ ALL TESTS PASSED!
```

### 2. Start the API Server

```bash
cd agribrain-dashboard/backend
python api_server.py
```

The API will start on `http://127.0.0.1:5001`

### 3. Start the Frontend

```bash
cd agribrain-dashboard
npm install  # If not already installed
npm run dev
```

The dashboard will be available at `http://localhost:3000`

## 🔌 API Endpoints

### Calculate Profit
```http
POST /calculate-profit
Content-Type: application/json

{
  "crop": "maize",
  "region": "Region IIa",
  "farm_size_ha": 10,
  "custom_yield": null,    // Optional
  "custom_price": null     // Optional
}
```

**Response:**
```json
{
  "crop": "Maize",
  "region": "Region IIa",
  "farm_size_ha": 10,
  "yield_per_ha": 5.5,
  "revenue": {
    "per_ha": 1925.0,
    "total": 19250.0
  },
  "costs": {
    "total": 11000.0,
    "breakdown_scaled": {
      "seed": 1200,
      "fertilizer": 4500,
      "chemicals": 800,
      ...
    }
  },
  "profit": {
    "gross_margin_total": 8250.0,
    "roi_percentage": 75.0
  },
  "break_even": {
    "yield_required": 3.14,
    "percentage_of_expected": 57.09
  }
}
```

### Get Suppliers
```http
GET /suppliers?crop=maize&region=Harare&input_type=seed
```

### Compare Crops
```http
POST /compare-crops
Content-Type: application/json

{
  "crops": ["maize", "soybean", "wheat"],
  "region": "Region IIa",
  "farm_size_ha": 10
}
```

### Get Available Crops
```http
GET /crops
```

### Get Crop Regions
```http
GET /crop-regions?crop=maize
```

## 💡 Usage Examples

### Example 1: Calculate Maize Profit

```python
from backend.profit_calculator import CropProfitCalculator

calculator = CropProfitCalculator()
result = calculator.calculate_profit(
    crop="maize",
    region="Region IIa",
    farm_size_ha=10
)

print(f"Gross Profit: ${result['profit']['gross_margin_total']:,.2f}")
print(f"ROI: {result['profit']['roi_percentage']}%")
```

### Example 2: Find Suppliers

```python
suppliers = calculator.get_supplier_recommendations(
    crop="maize",
    region="Harare"
)

for supplier in suppliers:
    print(f"{supplier['name']} - {supplier['contact']['phone']}")
```

### Example 3: Compare Crops

```python
comparison = calculator.compare_crops(
    crops=["maize", "soybean", "cotton"],
    region="Region IIa",
    farm_size_ha=10
)

print(f"Best crop: {comparison['best_crop']}")
```

## 📊 Data Sources

The profit calculator uses Zimbabwe-specific data from:
- ZimStat Agricultural Statistics
- Tobacco Industry Marketing Board (TIMB)
- Commercial Farmers Union
- Grain Marketing Board
- Major agricultural input suppliers

**Note:** Prices are indicative and subject to market fluctuations. Always verify current prices with suppliers.

## 🎨 UI Features

### Profit Calculator Tab
- **Crop Selection**: Dropdown with all available crops
- **Region Selection**: Automatically populated based on crop
- **Farm Size Input**: Flexible hectare input
- **Custom Values**: Optional custom yield and price overrides
- **Results Display**:
  - Summary card with key metrics (revenue, costs, profit, ROI)
  - Cost breakdown chart
  - Production details
  - Break-even analysis
  - Notes and recommendations
  - Supplier listings with contact details

### Chat Tab
- Evidence-backed Q&A powered by AgriBrain RAG engine
- Inline citations with source documents
- Markdown rendering

## 🔧 Customization

### Adding New Crops

Edit `backend/data/crop_profitability.json`:

```json
{
  "crops": {
    "new_crop": {
      "name": "New Crop",
      "regions": ["Region I", "Region IIa"],
      "yield_per_ha": {
        "Region I": 5.0,
        "Region IIa": 4.0
      },
      "price_per_tonne_usd": 300,
      "costs_per_ha_usd": {
        "seed": 100,
        "fertilizer": 400,
        ...
      },
      "total_cost_per_ha": 1000,
      "notes": "Specific notes about this crop"
    }
  }
}
```

### Adding New Suppliers

Edit `backend/data/suppliers.json`:

```json
{
  "suppliers": [
    {
      "id": "SUP011",
      "name": "New Supplier",
      "type": "Seeds & Fertilizers",
      "locations": ["Harare", "Bulawayo"],
      "contact": {
        "phone": "+263 xxx",
        "email": "info@supplier.com",
        "website": "https://supplier.com"
      },
      "products": {
        "maize_seed": {
          "varieties": ["Variety1", "Variety2"],
          "price_per_10kg": 45
        }
      },
      "delivery": true,
      "credit_facility": true
    }
  ]
}
```

## 🐛 Troubleshooting

### Calculator not initializing
- Check that `crop_profitability.json` and `suppliers.json` exist in `backend/data/`
- Verify JSON syntax is valid

### API errors
- Ensure Python dependencies are installed: `pip install fastapi uvicorn pydantic`
- Check that the backend server is running on port 5001

### Frontend not connecting
- Verify API_BASE URL in `ProfitCalculator.tsx` matches your backend
- Check CORS settings in `api_server.py`

## 📈 Future Enhancements

- [ ] Weather integration for yield predictions
- [ ] Market price updates via web scraping
- [ ] Multi-year profit projections
- [ ] Risk analysis and insurance recommendations
- [ ] Export results to PDF/Excel
- [ ] Mobile app version
- [ ] SMS-based calculator for feature phones
- [ ] Integration with mobile money for input purchasing

## 📝 License

Part of the AgriBrain agricultural intelligence platform for Zimbabwe.

## 🤝 Contributing

To add new data or features:
1. Test changes with `test_profit_calculator.py`
2. Update documentation
3. Submit changes for review

---

**Built with ❤️ for Zimbabwean farmers** 🇿🇼
