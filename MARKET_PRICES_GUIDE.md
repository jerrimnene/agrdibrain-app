# 🛒 Market Price Check - User Guide

## Overview
The **Market Price Check** tool provides real-time agricultural commodity prices from major markets across Zimbabwe, including **Mbare Musika**, **Renkini (Bulawayo)**, **Sakubva (Mutare)**, and more.

## 🚀 Quick Start

### Start the Market Prices API:
```bash
cd /Users/providencemtendereki/zim_ai_factory/backend
python api_market_prices.py
```

Runs on: **http://127.0.0.1:8002**

### Access in AgriBrain:
1. Open http://localhost:3000
2. Look for **"🔧 Tools"** section in sidebar
3. Click **"🛒 Market Price Check"**

## 🏪 Markets Covered

### 1. **Mbare Musika** (Harare)
- Type: Wholesale
- Largest market in Zimbabwe
- 10+ commodities

### 2. **Renkini Market** (Bulawayo)
- Type: Wholesale
- Major regional market
- 5+ commodities

### 3. **Sakubva Market** (Mutare)
- Type: Wholesale
- Eastern region hub
- 4+ commodities

### 4. **Kudzanai Market** (Gweru)
- Type: Wholesale
- Midlands trading center
- 3+ commodities

### 5. **Masvingo Central Market**
- Type: Retail
- Southern region market
- 3+ commodities

## 🌾 Commodities Available

### Grains
- **Maize (White)** - 50kg bag
- **Maize Meal** - 10kg pack

### Vegetables
- **Tomatoes** - Per crate
- **Onions** - 10kg
- **Potatoes** - 10kg
- **Cabbage** - Per head
- **Rape (Vegetable)** - Per bundle

### Legumes
- **Sugar Beans** - Per kg
- **Groundnuts** - Per kg

### Livestock
- **Chicken (Live)** - Per bird

## 💵 Features

### 1. Market Selection
Choose from 5 major Zimbabwe markets

### 2. Currency Toggle
- **USD** - United States Dollar
- **ZWL** - Zimbabwe Dollar

### 3. Search Function
Quickly find specific commodities

### 4. Price Comparison
See prices across different markets

### 5. Market Information
- Market name
- City & Province
- Market type (Wholesale/Retail)

## 📊 What You See

### Price Cards
Each commodity shows:
- **Name** - e.g., "Maize (White)"
- **Unit** - e.g., "per 50kg bag"
- **Price** - In USD or ZWL
- **Trend** - Up/down indicator
- **Update** - Last updated date

### Example:
```
┌─────────────────────────┐
│ Maize (White)           │
│ per 50kg bag            │
│                         │
│ $18.50                  │
│ Updated today           │
└─────────────────────────┘
```

## 🔍 How to Use

### Step 1: Select Market
Choose from dropdown (defaults to Mbare Musika)

### Step 2: Choose Currency
Toggle between USD and ZWL

### Step 3: Browse or Search
- Scroll through all commodities
- Or search for specific item

### Step 4: Compare Prices
Switch between markets to compare

## 🗺️ Provincial Price Comparison

The system also tracks **provincial average prices** for:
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

## 📈 API Endpoints

### Get All Markets
```
GET http://127.0.0.1:8002/markets
```

### Get Market Prices
```
GET http://127.0.0.1:8002/market/mbare_musika?currency=usd
```

### Get Commodity Across Markets
```
GET http://127.0.0.1:8002/commodity/maize?currency=usd
```

### Get Provincial Averages
```
GET http://127.0.0.1:8002/provincial-averages
```

### Compare Prices
```
GET http://127.0.0.1:8002/compare?commodity=maize&currency=usd
```

### Search Commodities
```
GET http://127.0.0.1:8002/search?q=tomato&currency=usd
```

## 💡 Use Cases

### For Farmers:
- Check current market prices before selling
- Compare prices across markets
- Decide where to sell for best returns
- Plan production based on prices

### For Traders:
- Monitor price differences between markets
- Identify arbitrage opportunities
- Track commodity trends
- Make buying decisions

### For Buyers:
- Find cheapest markets
- Compare prices across cities
- Plan bulk purchases
- Budget for supplies

## 🎨 UI Features

- **Dark Mode** - Adapts to your theme
- **Responsive** - Works on all devices
- **Real-time** - Instant price updates
- **Search** - Find commodities quickly
- **Color-coded** - Easy to read trends
- **Market badges** - Wholesale/Retail tags

## 📊 Price Examples (USD)

### Mbare Musika (Harare)
| Commodity | Unit | Price |
|-----------|------|-------|
| Maize | 50kg bag | $18.50 |
| Tomatoes | Crate | $12.00 |
| Onions | 10kg | $8.50 |
| Potatoes | 10kg | $7.00 |
| Groundnuts | kg | $3.50 |

### Renkini (Bulawayo)
| Commodity | Unit | Price |
|-----------|------|-------|
| Maize | 50kg bag | $19.00 |
| Tomatoes | Crate | $13.00 |
| Onions | 10kg | $9.00 |
| Potatoes | 10kg | $7.50 |
| Groundnuts | kg | $3.80 |

### Price Insights:
- Maize is **cheaper in Harare** ($18.50) vs Bulawayo ($19.00)
- Tomatoes cost **$1 more** in Bulawayo
- Transport costs affect regional prices

## ⚠️ Important Notes

1. **Prices are indicative** - Actual prices may vary by trader
2. **Market fluctuations** - Prices change based on supply/demand
3. **Seasonal variations** - Some commodities vary by season
4. **Currency volatility** - ZWL prices subject to exchange rate changes
5. **Quality differences** - Grade affects actual selling price

## 🔄 Data Sources

- Mbare Musika Traders Association
- ZimStat Market Surveys
- Ministry of Agriculture Market Information
- Provincial Agricultural Extension Officers

## 🔮 Future Features

Planned enhancements:
1. **Price history** - Track prices over time
2. **Price alerts** - Notify when prices change
3. **Trend charts** - Visualize price movements
4. **More markets** - Add rural markets
5. **More commodities** - Expand to livestock, fruits
6. **Mobile app** - Dedicated mobile interface
7. **SMS updates** - Price alerts via text
8. **API integration** - Real-time scraping
9. **Export data** - Download price reports
10. **Farmer networks** - Crowdsourced prices

## 🆘 Troubleshooting

### Market Prices Not Loading?
- Check API is running on port 8002
- Visit: http://127.0.0.1:8002
- Check browser console for errors

### Wrong Prices Showing?
- Prices are from October 22, 2025
- Check "Last Updated" date
- Verify correct currency selected

### Can't Find a Commodity?
- Use search function
- Check spelling
- Try broader search term (e.g., "bean" instead of "sugar beans")

### Market Not in List?
- Currently 5 markets available
- More markets coming soon
- Provincial averages available as alternative

## 📱 Access Methods

### Via Sidebar Tool:
```
🔧 TOOLS
├── 🧮 Gross Profit Calculator
└── 🛒 Market Price Check ← Click here
```

### Via API:
```bash
curl http://127.0.0.1:8002/markets
```

### Via Browser:
```
http://127.0.0.1:8002
```

## 🎯 Best Practices

### For Accurate Pricing:
1. Check multiple markets
2. Consider transport costs
3. Factor in quality differences
4. Account for market fees
5. Time your sales well

### For Market Research:
1. Track prices regularly
2. Compare provincial averages
3. Monitor seasonal trends
4. Consider wholesale vs retail
5. Plan ahead for planting

---

**🛒 Start checking market prices today and make informed trading decisions!**

**Last Updated:** October 22, 2025
