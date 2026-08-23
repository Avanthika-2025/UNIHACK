from typing import Optional

def build_title(brand: Optional[str], series: Optional[str], mpn: Optional[str], item_type: Optional[str], voltage: Optional[str], grit: Optional[str]) -> str:
    # We added voltage and grit to the title pieces
    pieces = [brand, series, mpn, item_type, voltage, grit]
    valid_pieces = []
    
    for piece in pieces:
        if piece and str(piece).strip().lower() != 'nan':
            valid_pieces.append(str(piece).strip())
            
    return " ".join(valid_pieces)

def build_invoice_desc(title: str) -> str:
    invoice = title.upper()
    return invoice[:40].strip() if len(invoice) > 40 else invoice

def build_mobile_desc(title: str) -> str:
    return title[:80].strip() if len(title) > 80 else title

def build_long_desc(brand: str, item_type: str, voltage: str, grit: str) -> str:
    specs = []
    if voltage: specs.append(f"{voltage}")
    if grit: specs.append(f"{grit} grit")
    
    spec_string = ", ".join(specs) if specs else "standard specifications"
    
    return f"{brand} {item_type} featuring {spec_string}. High-quality component for industrial applications."