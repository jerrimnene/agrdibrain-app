#!/usr/bin/env python3
"""
Profit Calculator API Endpoint for AgriBrain
Provides crop profitability calculations with regional and provincial breakdowns
"""

from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from profit_calculator import CropProfitCalculator
from typing import Optional, List
import uvicorn

app = FastAPI(title="AgriBrain Profit Calculator API", version="1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize calculator
calculator = CropProfitCalculator()

# Map provinces to natural regions
PROVINCE_TO_REGIONS = {
    "Harare": ["Region IIa"],
    "Bulawayo": ["Region III", "Region IV"],
    "Manicaland": ["Region I", "Region IIa"],
    "Mashonaland Central": ["Region I", "Region IIa"],
    "Mashonaland East": ["Region IIa", "Region IIb"],
    "Mashonaland West": ["Region IIa", "Region IIb"],
    "Masvingo": ["Region III", "Region IV", "Region V"],
    "Matabeleland North": ["Region III", "Region IV", "Region V"],
    "Matabeleland South": ["Region IV", "Region V"],
    "Midlands": ["Region IIb", "Region III", "Region IV"]
}

# Cities to provinces
CITY_TO_PROVINCE = {
    "Harare": "Harare",
    "Bulawayo": "Bulawayo",
    "Mutare": "Manicaland",
    "Gweru": "Midlands",
    "Kwekwe": "Midlands",
    "Kadoma": "Mashonaland West",
    "Masvingo": "Masvingo",
    "Chinhoyi": "Mashonaland West",
    "Marondera": "Mashonaland East",
    "Kariba": "Mashonaland West",
    "Karoi": "Mashonaland West",
    "Bindura": "Mashonaland Central",
    "Beitbridge": "Matabeleland South",
    "Hwange": "Matabeleland North",
    "Chiredzi": "Masvingo",
    "Gwanda": "Matabeleland South",
    "Zvishavane": "Midlands"
}

@app.get("/")
def root():
    return {
        "message": "AgriBrain Profit Calculator API",
        "endpoints": {
            "/calculate": "Calculate profit for a crop",
            "/compare": "Compare multiple crops",
            "/crops": "Get available crops",
            "/regions": "Get regions for a crop",
            "/provinces": "Get all provinces",
            "/calculate-by-province": "Calculate by province",
            "/calculate-by-city": "Calculate by city"
        }
    }

@app.get("/crops")
def get_crops():
    """Get all available crops"""
    crops = calculator.get_available_crops()
    return {"crops": crops}

@app.get("/regions")
def get_regions(crop: str = Query(..., description="Crop name")):
    """Get suitable regions for a crop"""
    regions = calculator.get_crop_regions(crop)
    if not regions:
        raise HTTPException(status_code=404, detail=f"Crop '{crop}' not found")
    return {"crop": crop, "regions": regions}

@app.get("/provinces")
def get_provinces():
    """Get all provinces and their regions"""
    return {"provinces": PROVINCE_TO_REGIONS}

@app.get("/cities")
def get_cities():
    """Get all cities"""
    return {"cities": list(CITY_TO_PROVINCE.keys())}

@app.get("/calculate")
def calculate(
    crop: str = Query(..., description="Crop name"),
    region: str = Query(..., description="Region or province"),
    farm_size: float = Query(..., description="Farm size in hectares", gt=0),
    irrigated: bool = Query(False, description="Is farm irrigated?"),
    custom_yield: Optional[float] = Query(None, description="Custom yield per hectare"),
    custom_price: Optional[float] = Query(None, description="Custom price per unit")
):
    """Calculate profit for a specific crop and region"""
    try:
        result = calculator.calculate_profit(
            crop=crop,
            region=region,
            farm_size_ha=farm_size,
            custom_yield=custom_yield,
            custom_price=custom_price
        )
        result["irrigated"] = irrigated
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/calculate-by-province")
def calculate_by_province(
    crop: str = Query(..., description="Crop name"),
    province: str = Query(..., description="Province name"),
    farm_size: float = Query(..., description="Farm size in hectares", gt=0),
    irrigated: bool = Query(False, description="Is farm irrigated?")
):
    """Calculate profit by province (uses best suitable region)"""
    if province not in PROVINCE_TO_REGIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Province '{province}' not found. Available: {list(PROVINCE_TO_REGIONS.keys())}"
        )
    
    # Get regions for this province
    province_regions = PROVINCE_TO_REGIONS[province]
    crop_regions = calculator.get_crop_regions(crop)
    
    # Find best matching region
    suitable_regions = [r for r in province_regions if r in crop_regions]
    
    if not suitable_regions:
        raise HTTPException(
            status_code=400,
            detail=f"{crop} cannot be grown in {province}. Suitable provinces: {', '.join([p for p, r in PROVINCE_TO_REGIONS.items() if any(cr in r for cr in crop_regions)])}"
        )
    
    # Use first suitable region (typically highest yield)
    region = suitable_regions[0]
    
    try:
        result = calculator.calculate_profit(
            crop=crop,
            region=region,
            farm_size_ha=farm_size
        )
        result["province"] = province
        result["irrigated"] = irrigated
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/calculate-by-city")
def calculate_by_city(
    crop: str = Query(..., description="Crop name"),
    city: str = Query(..., description="City name"),
    farm_size: float = Query(..., description="Farm size in hectares", gt=0),
    irrigated: bool = Query(False, description="Is farm irrigated?")
):
    """Calculate profit by city"""
    if city not in CITY_TO_PROVINCE:
        raise HTTPException(
            status_code=400,
            detail=f"City '{city}' not found. Available: {list(CITY_TO_PROVINCE.keys())}"
        )
    
    province = CITY_TO_PROVINCE[city]
    
    try:
        result = calculate_by_province(crop, province, farm_size, irrigated)
        result["city"] = city
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/compare")
def compare_crops(
    crops: str = Query(..., description="Comma-separated crop names"),
    region: str = Query(..., description="Region name"),
    farm_size: float = Query(..., description="Farm size in hectares", gt=0)
):
    """Compare multiple crops"""
    crop_list = [c.strip() for c in crops.split(",")]
    
    try:
        result = calculator.compare_crops(crop_list, region, farm_size)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)
