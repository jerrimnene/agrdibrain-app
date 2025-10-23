# 🚀 Quick Start Guide - AgriBrain with Profit Calculator

## What You've Built

A complete agricultural intelligence system for Zimbabwe featuring:
- 💬 **Evidence-based Chat**: Ask questions backed by agricultural documents
- 💰 **Profit Calculator**: Calculate crop profitability with supplier recommendations
- 📊 **5 Major Crops**: Maize, Tobacco, Cotton, Wheat, Soybean
- 🏪 **10+ Suppliers**: Complete contact and product information

## Start the System (3 Steps)

### Step 1: Start the Backend API

```bash
cd /Users/providencemtendereki/zim_ai_factory/agribrain-dashboard/backend
python api_server.py
```

✅ You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://127.0.0.1:5001
```

### Step 2: Start the Frontend (New Terminal)

```bash
cd /Users/providencemtendereki/zim_ai_factory/agribrain-dashboard
npm run dev
```

✅ You should see:
```
  ▲ Next.js 14.x.x
  - Local:        http://localhost:3000
```

### Step 3: Open in Browser

Navigate to: **http://localhost:3000**

## Using the System

### 💬 Chat Tab (Evidence-based Q&A)

Ask questions like:
- "What's the best maize variety for Region III?"
- "When should I apply fertilizer to tobacco?"
- "How do I control fall armyworm in maize?"

The system will respond with evidence-backed answers and source citations.

### 💰 Profit Calculator Tab

1. **Select Crop**: Choose from Maize, Tobacco, Cotton, Wheat, or Soybean
2. **Select Region**: Pick your agricultural region
3. **Enter Farm Size**: Input your farm size in hectares
4. **Optional**: Add custom yield or price estimates
5. **Click Calculate**: Get instant profit analysis!

#### What You'll See:
- **Total Revenue & Costs**
- **Gross Profit & ROI**
- **Detailed Cost Breakdown** (seed, fertilizer, chemicals, labor, etc.)
- **Break-even Analysis**
- **Supplier Recommendations** with contact details

## Example Calculations

### Example 1: 10 Hectare Maize Farm in Region IIa

**Results:**
- Revenue: $19,250
- Costs: $11,000
- Profit: $8,250
- ROI: 75%

**Top Suppliers in Harare:**
1. SeedCo Zimbabwe - +263 242 621621
2. Windmill (Pvt) Ltd - +263 242 667791
3. ZFC - +263 242 621721

### Example 2: Compare Crops

Compare Maize vs Soybean in Region IIa:
- **Maize**: $8,250 profit (75% ROI) ✅ Best
- **Soybean**: $4,750 profit (53% ROI)

## Testing Without the UI

You can also test the calculator directly:

```bash
cd /Users/providencemtendereki/zim_ai_factory
python backend/test_profit_calculator.py
```

## API Documentation

Once the backend is running, visit:
- **API Docs**: http://127.0.0.1:5001/docs
- **Try endpoints interactively** using the Swagger UI

### Key Endpoints:

```http
POST /calculate-profit     # Calculate crop profitability
GET  /suppliers            # Get supplier recommendations
POST /compare-crops        # Compare multiple crops
GET  /crops                # List all available crops
GET  /crop-regions         # Get regions for a crop
GET  /query                # Ask AgriBrain a question
```

## Troubleshooting

### Backend won't start
```bash
# Install dependencies
pip install fastapi uvicorn pydantic
```

### Frontend won't start
```bash
# Install dependencies
cd agribrain-dashboard
npm install
```

### Can't connect to backend
- Ensure backend is running on port 5001
- Check browser console for CORS errors
- Verify `API_BASE` in `ProfitCalculator.tsx` is `http://127.0.0.1:5001`

### Profit calculator returns error
```bash
# Verify data files exist
ls -la /Users/providencemtendereki/zim_ai_factory/backend/data/
# Should show: crop_profitability.json, suppliers.json
```

## What's Next?

### Add Your Own Data

**Add more crops:**
Edit `backend/data/crop_profitability.json`

**Add more suppliers:**
Edit `backend/data/suppliers.json`

### Enhance the UI

The React component is in:
`agribrain-dashboard/src/components/ProfitCalculator.tsx`

### Add New Features

Ideas:
- Export results to PDF
- Save calculations to history
- Multi-year projections
- Weather integration
- Market price updates

## File Structure Reference

```
zim_ai_factory/
├── backend/
│   ├── data/
│   │   ├── crop_profitability.json    ← Crop data
│   │   └── suppliers.json              ← Supplier data
│   ├── profit_calculator.py            ← Core engine
│   └── test_profit_calculator.py       ← Tests
│
└── agribrain-dashboard/
    ├── backend/
    │   └── api_server.py               ← API server
    └── src/
        ├── app/
        │   └── page.tsx                ← Main page (tabs)
        └── components/
            └── ProfitCalculator.tsx    ← Calculator UI
```

## Support

For detailed documentation, see:
- `PROFIT_CALCULATOR_README.md` - Full system documentation
- `README.md` - General AgriBrain documentation

---

**Happy farming! 🌾** Built for Zimbabwean farmers 🇿🇼
