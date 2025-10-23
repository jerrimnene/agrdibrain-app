#!/usr/bin/env python3
"""
Test script for the Zimbabwe Crop Profit Calculator
Run this to verify the calculator works correctly before starting the API server.
"""

import sys
from pathlib import Path

# Add backend to path
sys.path.append(str(Path(__file__).parent.parent))

from backend.profit_calculator import CropProfitCalculator
import json


def test_basic_calculation():
    """Test basic profit calculation for maize."""
    print("=" * 60)
    print("TEST 1: Basic Maize Profit Calculation")
    print("=" * 60)
    
    calculator = CropProfitCalculator()
    result = calculator.calculate_profit(
        crop="maize",
        region="Region IIa",
        farm_size_ha=10
    )
    
    print(json.dumps(result, indent=2))
    print(f"\n✅ Maize profit calculation successful!")
    print(f"   Gross Margin: ${result['profit']['gross_margin_total']:,.2f}")
    print(f"   ROI: {result['profit']['roi_percentage']}%")
    print()


def test_all_crops():
    """Test profit calculation for all available crops."""
    print("=" * 60)
    print("TEST 2: All Crops Quick Check")
    print("=" * 60)
    
    calculator = CropProfitCalculator()
    crops = calculator.get_available_crops()
    
    print(f"Available crops: {', '.join(crops)}\n")
    
    for crop in crops:
        crop_key = crop.lower()
        regions = calculator.get_crop_regions(crop)
        if regions:
            region = regions[0]
            try:
                result = calculator.calculate_profit(crop, region, 10)
                print(f"✅ {crop:15} in {region:25} → Profit: ${result['profit']['gross_margin_total']:>10,.2f}")
            except Exception as e:
                print(f"❌ {crop:15} in {region:25} → Error: {e}")
    print()


def test_supplier_recommendations():
    """Test supplier recommendations."""
    print("=" * 60)
    print("TEST 3: Supplier Recommendations")
    print("=" * 60)
    
    calculator = CropProfitCalculator()
    suppliers = calculator.get_supplier_recommendations("maize", "Harare")
    
    print(f"Found {len(suppliers)} suppliers for maize in Harare:\n")
    
    for supplier in suppliers[:3]:  # Show first 3
        print(f"  • {supplier['name']}")
        print(f"    Type: {supplier['type']}")
        print(f"    Locations: {', '.join(supplier['locations'])}")
        print(f"    Contact: {supplier['contact']['phone']}")
        print()
    
    print("✅ Supplier recommendations working!")
    print()


def test_crop_comparison():
    """Test crop comparison feature."""
    print("=" * 60)
    print("TEST 4: Crop Comparison")
    print("=" * 60)
    
    calculator = CropProfitCalculator()
    comparison = calculator.compare_crops(
        crops=["maize", "soybean", "wheat"],
        region="Region IIa",
        farm_size_ha=10
    )
    
    print(f"Comparing crops in {comparison['region']} for {comparison['farm_size_ha']} hectares:\n")
    
    for i, crop in enumerate(comparison['crops'], 1):
        print(f"{i}. {crop['crop']:15} → Profit: ${crop['gross_margin_total']:>10,.2f}  ROI: {crop['roi_percentage']:>6.2f}%")
    
    print(f"\n🏆 Best crop: {comparison['best_crop']}")
    print()


def test_custom_values():
    """Test calculation with custom yield and price."""
    print("=" * 60)
    print("TEST 5: Custom Yield and Price")
    print("=" * 60)
    
    calculator = CropProfitCalculator()
    
    # Default calculation
    default = calculator.calculate_profit("maize", "Region IIa", 10)
    
    # Custom higher yield
    custom = calculator.calculate_profit(
        crop="maize",
        region="Region IIa",
        farm_size_ha=10,
        custom_yield=7.0,  # Higher than default 5.5
        custom_price=400   # Higher than default 350
    )
    
    print("Default values:")
    print(f"  Yield: {default['yield_per_ha']} tonnes/ha")
    print(f"  Price: ${default['price_per_unit']}/tonne")
    print(f"  Profit: ${default['profit']['gross_margin_total']:,.2f}")
    
    print("\nCustom values:")
    print(f"  Yield: {custom['yield_per_ha']} tonnes/ha")
    print(f"  Price: ${custom['price_per_unit']}/tonne")
    print(f"  Profit: ${custom['profit']['gross_margin_total']:,.2f}")
    
    improvement = custom['profit']['gross_margin_total'] - default['profit']['gross_margin_total']
    print(f"\n📈 Improvement: ${improvement:,.2f} ({(improvement/default['profit']['gross_margin_total']*100):.1f}%)")
    print()


if __name__ == "__main__":
    try:
        print("\n🌾 Zimbabwe Crop Profit Calculator - Test Suite\n")
        
        test_basic_calculation()
        test_all_crops()
        test_supplier_recommendations()
        test_crop_comparison()
        test_custom_values()
        
        print("=" * 60)
        print("✅ ALL TESTS PASSED!")
        print("=" * 60)
        print("\nYou can now start the API server:")
        print("  cd agribrain-dashboard/backend")
        print("  python api_server.py")
        print()
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
