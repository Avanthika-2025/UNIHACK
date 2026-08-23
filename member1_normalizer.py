from typing import Dict, Any

def member1_normalize(excel_row: Dict[str, Any]) -> Dict[str, str]:
    """Cleans raw Excel rows and handles missing data gracefully."""
    
    # Safely extract data, defaulting to empty strings if missing
    raw_brand = str(excel_row.get("Raw_Brand", "")).strip()
    raw_mpn = str(excel_row.get("Raw_PartNumber", "")).strip()

    # Standardize Brand
    if raw_brand.lower() == 'nan' or not raw_brand:
        brand = "Generic"
    else:
        brand = raw_brand.title() 

    # Standardize MPN
    if raw_mpn.lower() == 'nan' or not raw_mpn:
        mpn = "UNKNOWN-PART"
    else:
        mpn = raw_mpn.upper()

    return {
        "brand": brand,
        "mpn": mpn
    }