"""
Zimbabwe Crop Profitability Calculator Engine
Computes gross margins, cost breakdowns, break-even points, and ROI for various crops.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional


class CropProfitCalculator:
    def __init__(self, data_dir: str = None):
        """Initialize calculator with crop and supplier data."""
        if data_dir is None:
            data_dir = Path(__file__).parent / "data"
        else:
            data_dir = Path(data_dir)
        
        # Load crop profitability data
        with open(data_dir / "crop_profitability.json", "r") as f:
            self.crop_data = json.load(f)
        
        # Load supplier data
        with open(data_dir / "suppliers.json", "r") as f:
            self.supplier_data = json.load(f)
    
    def calculate_profit(
        self,
        crop: str,
        region: str,
        farm_size_ha: float,
        custom_yield: Optional[float] = None,
        custom_price: Optional[float] = None
    ) -> Dict:
        """
        Calculate comprehensive profit analysis for a crop.
        
        Args:
            crop: Crop name (e.g., 'maize', 'tobacco', 'cotton')
            region: Growing region
            farm_size_ha: Farm size in hectares
            custom_yield: Optional custom yield per hectare (overrides default)
            custom_price: Optional custom price (overrides default)
        
        Returns:
            Dictionary with detailed profit calculations and recommendations
        """
        crop_key = crop.lower()
        
        if crop_key not in self.crop_data["crops"]:
            raise ValueError(f"Crop '{crop}' not found in database")
        
        crop_info = self.crop_data["crops"][crop_key]
        
        # Check if region is valid
        if region not in crop_info["regions"]:
            available_regions = ", ".join(crop_info["regions"])
            raise ValueError(
                f"Region '{region}' not suitable for {crop}. "
                f"Available regions: {available_regions}"
            )
        
        # Get yield for the region
        yield_per_ha = custom_yield if custom_yield else crop_info["yield_per_ha"][region]
        
        # Get price
        if crop_key == "tobacco":
            price_per_unit = custom_price if custom_price else crop_info["price_per_kg_usd"]
            yield_unit = "kg"
            yield_per_ha_in_kg = yield_per_ha * 1000  # Convert tonnes to kg
            revenue_per_ha = yield_per_ha_in_kg * price_per_unit
        elif crop_key == "cotton":
            price_per_unit = custom_price if custom_price else crop_info["price_per_kg_usd"]
            yield_unit = "kg"
            yield_per_ha_in_kg = yield_per_ha * 1000  # Convert tonnes to kg
            revenue_per_ha = yield_per_ha_in_kg * price_per_unit
        else:
            price_per_unit = custom_price if custom_price else crop_info["price_per_tonne_usd"]
            yield_unit = "tonnes"
            revenue_per_ha = yield_per_ha * price_per_unit
        
        # Get costs
        costs_per_ha = crop_info["costs_per_ha_usd"]
        total_cost_per_ha = crop_info["total_cost_per_ha"]
        
        # Calculate totals
        total_revenue = revenue_per_ha * farm_size_ha
        total_costs = total_cost_per_ha * farm_size_ha
        gross_margin = total_revenue - total_costs
        gross_margin_per_ha = revenue_per_ha - total_cost_per_ha
        
        # Calculate ROI
        roi_percentage = (gross_margin / total_costs) * 100 if total_costs > 0 else 0
        
        # Calculate break-even
        break_even_yield = total_cost_per_ha / price_per_unit if price_per_unit > 0 else 0
        break_even_percentage = (break_even_yield / yield_per_ha) * 100 if yield_per_ha > 0 else 0
        
        # Scale costs by farm size for detailed breakdown
        scaled_costs = {
            category: amount * farm_size_ha 
            for category, amount in costs_per_ha.items()
        }
        
        result = {
            "crop": crop_info["name"],
            "region": region,
            "farm_size_ha": farm_size_ha,
            "yield_per_ha": yield_per_ha,
            "yield_unit": yield_unit,
            "price_per_unit": price_per_unit,
            "currency": self.crop_data["currency"],
            "revenue": {
                "per_ha": round(revenue_per_ha, 2),
                "total": round(total_revenue, 2)
            },
            "costs": {
                "per_ha": total_cost_per_ha,
                "total": round(total_costs, 2),
                "breakdown": costs_per_ha,
                "breakdown_scaled": {k: round(v, 2) for k, v in scaled_costs.items()}
            },
            "profit": {
                "gross_margin_per_ha": round(gross_margin_per_ha, 2),
                "gross_margin_total": round(gross_margin, 2),
                "roi_percentage": round(roi_percentage, 2)
            },
            "break_even": {
                "yield_required": round(break_even_yield, 2),
                "percentage_of_expected": round(break_even_percentage, 2)
            },
            "notes": crop_info.get("notes", "")
        }
        
        return result
    
    def get_supplier_recommendations(
        self,
        crop: str,
        region: Optional[str] = None,
        input_type: Optional[str] = None
    ) -> List[Dict]:
        """
        Get supplier recommendations for a specific crop and region.
        
        Args:
            crop: Crop name
            region: Optional region to filter suppliers by location
            input_type: Optional input type filter ('seed', 'fertilizer', 'chemical')
        
        Returns:
            List of recommended suppliers with contact info and pricing
        """
        crop_key = crop.lower()
        recommendations = []
        
        for supplier in self.supplier_data["suppliers"]:
            products = supplier["products"]
            
            # Check if supplier has relevant products for this crop
            relevant = False
            available_products = []
            
            # Check for seed
            seed_key = f"{crop_key}_seed"
            if seed_key in products:
                if not input_type or input_type == "seed":
                    relevant = True
                    available_products.append({
                        "type": "seed",
                        "details": products[seed_key]
                    })
            
            # Check for fertilizers
            if "fertilizers" in products:
                if not input_type or input_type == "fertilizer":
                    relevant = True
                    available_products.append({
                        "type": "fertilizer",
                        "details": products["fertilizers"]
                    })
            
            # Check for chemicals
            if "chemicals" in products or f"{crop_key}_chemicals" in products:
                if not input_type or input_type == "chemical":
                    relevant = True
                    chem_details = products.get("chemicals") or products.get(f"{crop_key}_chemicals")
                    available_products.append({
                        "type": "chemical",
                        "details": chem_details
                    })
            
            # Filter by region if specified
            if relevant:
                if region:
                    # Check if supplier has presence in the region
                    region_match = any(
                        region.lower() in loc.lower() 
                        for loc in supplier["locations"]
                    )
                    if not region_match:
                        continue
                
                recommendations.append({
                    "name": supplier["name"],
                    "type": supplier["type"],
                    "locations": supplier["locations"],
                    "contact": supplier["contact"],
                    "products": available_products,
                    "delivery": supplier.get("delivery", False),
                    "credit_facility": supplier.get("credit_facility", False),
                    "contract_farming": supplier.get("contract_farming", False)
                })
        
        return recommendations
    
    def compare_crops(
        self,
        crops: List[str],
        region: str,
        farm_size_ha: float
    ) -> Dict:
        """
        Compare profitability of multiple crops for the same region and farm size.
        
        Args:
            crops: List of crop names to compare
            region: Growing region
            farm_size_ha: Farm size in hectares
        
        Returns:
            Comparison data for all crops
        """
        comparisons = []
        
        for crop in crops:
            try:
                result = self.calculate_profit(crop, region, farm_size_ha)
                comparisons.append({
                    "crop": result["crop"],
                    "gross_margin_total": result["profit"]["gross_margin_total"],
                    "roi_percentage": result["profit"]["roi_percentage"],
                    "total_revenue": result["revenue"]["total"],
                    "total_costs": result["costs"]["total"]
                })
            except ValueError as e:
                # Skip crops not suitable for this region
                continue
        
        # Sort by gross margin (highest first)
        comparisons.sort(key=lambda x: x["gross_margin_total"], reverse=True)
        
        return {
            "region": region,
            "farm_size_ha": farm_size_ha,
            "crops": comparisons,
            "best_crop": comparisons[0]["crop"] if comparisons else None
        }
    
    def get_available_crops(self) -> List[str]:
        """Get list of all available crops in the database."""
        return [crop_info["name"] for crop_info in self.crop_data["crops"].values()]
    
    def get_crop_regions(self, crop: str) -> List[str]:
        """Get list of suitable regions for a specific crop."""
        crop_key = crop.lower()
        if crop_key in self.crop_data["crops"]:
            return self.crop_data["crops"][crop_key]["regions"]
        return []


# Example usage
if __name__ == "__main__":
    calculator = CropProfitCalculator()
    
    # Calculate profit for maize in Region IIa, 10 hectares
    result = calculator.calculate_profit("maize", "Region IIa", 10)
    print(json.dumps(result, indent=2))
    
    # Get supplier recommendations
    suppliers = calculator.get_supplier_recommendations("maize", "Harare")
    print(f"\n{len(suppliers)} suppliers found for maize in Harare")
    
    # Compare crops
    comparison = calculator.compare_crops(
        ["maize", "soybean", "wheat"],
        "Region IIa",
        10
    )
    print(f"\nBest crop for Region IIa: {comparison['best_crop']}")
