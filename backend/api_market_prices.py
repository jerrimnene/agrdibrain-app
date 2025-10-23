#!/usr/bin/env python3
"""
Market Prices API for AgriBrain
Provides real-time market prices from Mbare Musika and other Zimbabwe markets
"""

from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List, Dict
import json
from pathlib import Path
import uvicorn

app = FastAPI(title="AgriBrain Market Prices API", version="1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load market prices data
DATA_PATH = Path(__file__).parent / "data" / "market_prices.json"
with open(DATA_PATH, "r") as f:
    market_data = json.load(f)

@app.get("/")
def root():
    return {
        "message": "AgriBrain Market Prices API",
        "endpoints": {
            "/markets": "Get all markets",
            "/market/{market_id}": "Get specific market prices",
            "/commodities": "Get all commodities",
            "/commodity/{commodity_id}": "Get commodity prices across markets",
            "/provincial-averages": "Get provincial average prices",
            "/province/{province}": "Get province prices",
            "/compare": "Compare prices across markets",
            "/search": "Search for commodity prices"
        },
        "featured_markets": ["Mbare Musika", "Renkini (Bulawayo)", "Sakubva (Mutare)"],
        "last_updated": market_data["last_updated"]
    }

@app.get("/markets")
def get_markets():
    """Get all available markets"""
    markets_list = []
    for market_id, market in market_data["markets"].items():
        markets_list.append({
            "id": market_id,
            "name": market["name"],
            "city": market["city"],
            "province": market["province"],
            "type": market["type"],
            "commodities_count": len(market["prices"])
        })
    return {"markets": markets_list, "count": len(markets_list)}

@app.get("/market/{market_id}")
def get_market(market_id: str, currency: str = Query("usd", regex="^(usd|zwl|both)$")):
    """Get detailed prices for a specific market"""
    if market_id not in market_data["markets"]:
        raise HTTPException(status_code=404, detail=f"Market '{market_id}' not found")
    
    market = market_data["markets"][market_id]
    
    # Format prices based on currency preference
    prices_list = []
    for commodity_id, price_data in market["prices"].items():
        price_info = {
            "id": commodity_id,
            "name": price_data["name"],
            "unit": price_data["unit"],
            "last_updated": price_data["last_updated"]
        }
        
        if currency == "usd":
            price_info["price"] = price_data["price_usd"]
            price_info["currency"] = "USD"
        elif currency == "zwl":
            price_info["price"] = price_data["price_zwl"]
            price_info["currency"] = "ZWL"
        else:  # both
            price_info["price_usd"] = price_data["price_usd"]
            price_info["price_zwl"] = price_data["price_zwl"]
        
        prices_list.append(price_info)
    
    return {
        "market": {
            "id": market_id,
            "name": market["name"],
            "city": market["city"],
            "province": market["province"],
            "type": market["type"]
        },
        "prices": prices_list,
        "count": len(prices_list)
    }

@app.get("/commodities")
def get_commodities():
    """Get all available commodities"""
    return {"commodities": market_data["commodities"], "count": len(market_data["commodities"])}

@app.get("/commodity/{commodity_id}")
def get_commodity(commodity_id: str, currency: str = Query("usd", regex="^(usd|zwl|both)$")):
    """Get prices for a specific commodity across all markets"""
    # Find commodity info
    commodity_info = next((c for c in market_data["commodities"] if c["id"] == commodity_id), None)
    if not commodity_info:
        raise HTTPException(status_code=404, detail=f"Commodity '{commodity_id}' not found")
    
    # Collect prices from all markets
    prices_by_market = []
    for market_id, market in market_data["markets"].items():
        if commodity_id in market["prices"]:
            price_data = market["prices"][commodity_id]
            market_price = {
                "market_id": market_id,
                "market_name": market["name"],
                "city": market["city"],
                "province": market["province"],
                "type": market["type"],
                "last_updated": price_data["last_updated"]
            }
            
            if currency == "usd":
                market_price["price"] = price_data["price_usd"]
                market_price["currency"] = "USD"
            elif currency == "zwl":
                market_price["price"] = price_data["price_zwl"]
                market_price["currency"] = "ZWL"
            else:  # both
                market_price["price_usd"] = price_data["price_usd"]
                market_price["price_zwl"] = price_data["price_zwl"]
            
            prices_by_market.append(market_price)
    
    # Calculate min/max/avg
    if prices_by_market and currency != "both":
        prices = [p["price"] for p in prices_by_market]
        stats = {
            "min": min(prices),
            "max": max(prices),
            "average": round(sum(prices) / len(prices), 2),
            "currency": "USD" if currency == "usd" else "ZWL"
        }
    else:
        stats = None
    
    return {
        "commodity": commodity_info,
        "prices": prices_by_market,
        "stats": stats,
        "markets_count": len(prices_by_market)
    }

@app.get("/provincial-averages")
def get_provincial_averages():
    """Get provincial average prices for all commodities"""
    return {
        "provincial_averages": market_data["provincial_averages"],
        "currency": "USD",
        "note": "Average prices across markets in each province"
    }

@app.get("/province/{province}")
def get_province_prices(province: str):
    """Get average prices for a specific province"""
    if province not in market_data["provincial_averages"]:
        raise HTTPException(
            status_code=404,
            detail=f"Province '{province}' not found. Available: {list(market_data['provincial_averages'].keys())}"
        )
    
    return {
        "province": province,
        "prices": market_data["provincial_averages"][province],
        "currency": "USD"
    }

@app.get("/compare")
def compare_markets(
    commodity: str = Query(..., description="Commodity ID"),
    markets: str = Query(None, description="Comma-separated market IDs (leave empty for all)"),
    currency: str = Query("usd", regex="^(usd|zwl)$")
):
    """Compare prices for a commodity across multiple markets"""
    # Parse market IDs
    if markets:
        market_ids = [m.strip() for m in markets.split(",")]
    else:
        market_ids = list(market_data["markets"].keys())
    
    # Collect prices
    comparison = []
    for market_id in market_ids:
        if market_id not in market_data["markets"]:
            continue
        
        market = market_data["markets"][market_id]
        if commodity not in market["prices"]:
            continue
        
        price_data = market["prices"][commodity]
        comparison.append({
            "market_id": market_id,
            "market_name": market["name"],
            "city": market["city"],
            "province": market["province"],
            "price": price_data[f"price_{currency}"],
            "currency": currency.upper()
        })
    
    if not comparison:
        raise HTTPException(status_code=404, detail=f"No prices found for '{commodity}' in selected markets")
    
    # Sort by price
    comparison.sort(key=lambda x: x["price"])
    
    # Add price difference from cheapest
    cheapest_price = comparison[0]["price"]
    for item in comparison:
        item["difference_from_cheapest"] = round(item["price"] - cheapest_price, 2)
        item["percentage_difference"] = round(((item["price"] - cheapest_price) / cheapest_price * 100), 2) if cheapest_price > 0 else 0
    
    return {
        "commodity": commodity,
        "comparison": comparison,
        "cheapest_market": comparison[0]["market_name"],
        "most_expensive_market": comparison[-1]["market_name"],
        "price_range": {
            "min": comparison[0]["price"],
            "max": comparison[-1]["price"],
            "difference": round(comparison[-1]["price"] - comparison[0]["price"], 2)
        }
    }

@app.get("/search")
def search_prices(
    q: str = Query(..., description="Search query (commodity name)"),
    currency: str = Query("usd", regex="^(usd|zwl)$")
):
    """Search for commodity prices by name"""
    results = []
    query_lower = q.lower()
    
    for commodity in market_data["commodities"]:
        if query_lower in commodity["name"].lower():
            # Get prices from all markets
            prices = []
            for market_id, market in market_data["markets"].items():
                if commodity["id"] in market["prices"]:
                    price_data = market["prices"][commodity["id"]]
                    prices.append({
                        "market": market["name"],
                        "city": market["city"],
                        "price": price_data[f"price_{currency}"],
                        "currency": currency.upper()
                    })
            
            if prices:
                results.append({
                    "commodity": commodity,
                    "prices": prices
                })
    
    return {
        "query": q,
        "results": results,
        "count": len(results)
    }

if __name__ == "__main__":
    print("🛒 Starting Market Prices API on port 8002...")
    uvicorn.run(app, host="127.0.0.1", port=8002)
