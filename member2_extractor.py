from typing import Dict

def member2_ai_extract(normalized_data: Dict[str, str]) -> Dict[str, str]:
    brand = normalized_data.get("brand", "").lower()
    mpn = normalized_data.get("mpn", "")

    # Default baseline values
    series = "Standard Series"
    item_type = "Component"
    voltage = ""
    grit = ""

    # Simulated AI pattern matching
    if "acme" in brand:
        item_type = "Dishwasher"
        voltage = "120V"
    elif "beta" in brand:
        item_type = "Power Drill"
        voltage = "20V Max"
    elif "sand" in mpn.lower():
        item_type = "Abrasive Paper"
        grit = "120"
    
    # Notice we are now returning the exact column names you showed me!
    return {
        "series": series,
        "item_type": item_type,
        "extracted_voltage_rating": voltage,
        "extracted_grit": grit
    }