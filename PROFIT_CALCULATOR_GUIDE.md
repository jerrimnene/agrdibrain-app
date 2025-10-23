# 💰 Gross Profit Calculator - User Guide

## Overview
The **Gross Profit Calculator** is an integrated tool in AgriBrain that helps Zimbabwean farmers calculate crop profitability for **all major crops** grown in Zimbabwe, with support for **rainfed and irrigated** farming across **provinces, cities, and natural regions**.

## 🚀 How to Access

### Start the Calculator API (Backend):
```bash
cd /Users/providencemtendereki/zim_ai_factory/backend
python api_profit_calculator.py
```

Should start on: **http://127.0.0.1:8001**

### Start the Main App:
```bash
# Terminal 1: Main Chat API (port 8000)
cd backend
python api_server.py

# Terminal 2: Calculator API (port 8001)
cd backend
python api_profit_calculator.py

# Terminal 3: Frontend
cd frontend
npm run dev
```

## 📍 Location in Interface

In the AgriBrain sidebar, look for the **"Tools"** section:

```
┌─────────────────────────┐
│  🔧 TOOLS               │
│  ┌───────────────────┐  │
│  │ 🧮 Gross Profit   │  │
│  │    Calculator     │  │
│  └───────────────────┘  │
└─────────────────────────┘
```

Click to open the calculator modal.

## 🌾 Supported Crops

1. **Maize** - Rainfed (Regions I, IIa, IIb, III)
2. **Tobacco (Flue-cured)** - Rainfed & Irrigated (Mashonaland provinces)
3. **Cotton** - Rainfed (Gokwe, Muzarabani, Chiredzi, Lowveld)
4. **Wheat** - Irrigated (Mashonaland Central, Midlands, Manicaland)
5. **Soybean** - Rainfed (Region IIa, IIb, Midlands)

## 📍 Location Support

### By Province:
- Harare
- Bulawayo
- Manicaland
- Mashonaland Central
- Mashonaland East
- Mashonaland West
- Masvingo
- Matabeleland North
- Matabeleland South
- Midlands

### By City:
- **Major Cities:** Harare, Bulawayo, Mutare, Gweru, Kwekwe
- **Agricultural Towns:** Kadoma, Chinhoyi, Marondera, Karoi, Bindura
- **Regional Centers:** Chiredzi, Gwanda, Beitbridge, Hwange, etc.

### By Natural Region:
- Region I (High rainfall)
- Region IIa (Medium-high rainfall)
- Region IIb (Medium rainfall)
- Region III (Low-medium rainfall)
- Region IV (Low rainfall)
- Region V (Very low rainfall)

## 💡 How to Use

### Step 1: Select Crop
Choose from 5 major Zimbabwe crops:
- Maize
- Tobacco (Flue-cured)
- Cotton
- Wheat
- Soybean

### Step 2: Choose Location Type
Toggle between:
- **Province** (e.g., Mashonaland East)
- **City** (e.g., Harare)

### Step 3: Select Location
Pick your province or city from the dropdown.

### Step 4: Enter Farm Size
Input your farm size in **hectares** (e.g., 10).

### Step 5: Irrigation Type
Check the box if your farm is **irrigated**.
Leave unchecked for **rainfed** farming.

### Step 6: Calculate
Click **"Calculate Gross Profit"** button.

## 📊 What You Get

### Revenue Card (Green)
- Total revenue for your farm
- Revenue per hectare
- Based on current market prices

### Costs Card (Red)
- Total production costs
- Cost per hectare
- Detailed breakdown by category

### Profit Card (Blue)
- **Gross Profit** (Revenue - Costs)
- **ROI %** (Return on Investment)
- Color-coded: Green (profit) / Red (loss)

### Cost Breakdown Section
Detailed costs for:
- Seed
- Fertilizer
- Chemicals
- Labor
- Fuel/Machinery
- Irrigation (if applicable)
- Transport
- Other costs

### Farm Summary
Shows your configuration:
- Crop name
- Province/City
- Farm size
- Rainfed vs Irrigated

## 💰 Example Calculation

**Input:**
- Crop: Maize
- Province: Mashonaland East
- Farm Size: 10 hectares
- Type: Rainfed

**Output:**
```
Revenue:  $30,250.00  ($3,025/ha)
Costs:    $11,000.00  ($1,100/ha)
Profit:   $19,250.00  (ROI: 175%)
```

**Cost Breakdown:**
- Seed: $1,200
- Fertilizer: $4,500
- Chemicals: $800
- Labor: $2,000
- Fuel/Machinery: $1,500
- Transport: $500
- Other: $500

## 🌧️ Rainfed vs 💧 Irrigated

### Rainfed (Default)
- Relies on natural rainfall
- Lower costs (no irrigation expenses)
- Yields vary by natural region
- Suitable for most crops in high-rainfall areas

### Irrigated
- Requires irrigation infrastructure
- Higher costs (irrigation, water, energy)
- More consistent yields
- Essential for wheat and dry-season crops
- Can increase yields for other crops

**Note:** Current version tracks irrigation status. Future updates will adjust yields and costs accordingly.

## 🗺️ Regional Suitability

### Maize
✅ Regions I, IIa, IIb, III
❌ Regions IV, V (too dry)

### Tobacco
✅ Mashonaland provinces (high altitude, good rainfall)
❌ Lowveld regions (too hot)

### Cotton
✅ Gokwe, Muzarabani, Chiredzi, Lowveld
❌ High-altitude cold regions

### Wheat
✅ Mashonaland Central, Midlands (irrigated), Manicaland
❌ Hot lowveld regions
⚠️ Requires irrigation in most areas

### Soybean
✅ Regions IIa, IIb, Midlands
❌ Very dry regions

## 📈 API Endpoints

### Get Crops
```
GET http://127.0.0.1:8001/crops
```

### Get Provinces
```
GET http://127.0.0.1:8001/provinces
```

### Get Cities
```
GET http://127.0.0.1:8001/cities
```

### Calculate by Province
```
GET http://127.0.0.1:8001/calculate-by-province?crop=Maize&province=Mashonaland East&farm_size=10&irrigated=false
```

### Calculate by City
```
GET http://127.0.0.1:8001/calculate-by-city?crop=Maize&city=Harare&farm_size=10&irrigated=false
```

## 🎨 UI Features

- **Dark Mode Support** - Adapts to your theme preference
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Animated Modal** - Smooth open/close transitions
- **Real-time Calculation** - Instant results
- **Color-Coded Results** - Easy to read profit/loss indicators
- **Detailed Breakdown** - Understand where your costs go

## 🔧 Data Sources

Profitability data sourced from:
- ZimStat Agricultural Statistics
- Tobacco Industry Marketing Board (TIMB)
- Commercial Farmers Union (CFU)
- Grain Marketing Board (GMB)
- Last Updated: October 2025

## ⚠️ Important Notes

1. **Prices are estimates** based on recent market averages
2. **Yields vary** by soil quality, management, and weather
3. **Costs may differ** based on supplier and location
4. **Use as a guide** for planning, not exact prediction
5. **Consult agricultural extension officers** for specific advice

## 🆘 Troubleshooting

### Calculator Not Opening?
- Check that Calculator API is running on port 8001
- Refresh the page
- Check browser console for errors

### No Crops Showing?
- Verify API is running: http://127.0.0.1:8001/crops
- Check network connection
- Restart the Calculator API

### Calculation Error?
- Ensure all fields are filled
- Check if crop is suitable for selected location
- Try a different province/city

### "Crop cannot be grown in this province"?
- The crop-province combination isn't suitable
- Try a different location or crop
- Check regional suitability section above

## 🔮 Future Enhancements

Planned features:
1. **Custom yield/price inputs** - Override defaults
2. **Multi-year projections** - See long-term profitability
3. **Compare multiple crops** - Side-by-side comparison
4. **Export to PDF/Excel** - Save and share results
5. **Seasonal adjustments** - Account for planting season
6. **Weather integration** - Adjust for rainfall forecasts
7. **Loan calculator** - Factor in financing costs
8. **Break-even analysis** - Find your minimum yield
9. **Supplier recommendations** - Where to buy inputs
10. **Historical data** - Track profitability over time

## 📞 Support

For issues or questions:
1. Check this guide
2. Test API endpoints directly
3. Review backend logs
4. Check browser DevTools console

---

**🎉 Start calculating your farm profitability today!**
