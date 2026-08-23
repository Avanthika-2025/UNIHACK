import sys
from typing import Any, Dict, List
import pandas as pd

# Import tools
from cache_manager import get_cached_result, save_to_cache, setup_cache
from description_builder import (
    build_invoice_desc,
    build_long_desc,
    build_mobile_desc,
    build_title,
)

# Import teammate tools
from member1_normalizer import member1_normalize
from member2_extractor import member2_ai_extract


# ==========================================
# MEMBER 3: PIPELINE INTEGRATION
# ==========================================
def run_pipeline(input_excel_path: str, output_excel_path: str) -> None:
    print(f"\nStarting the factory line with {input_excel_path}...")

    # 1. Load the raw Excel file
    try:
        raw_df = pd.read_excel(input_excel_path)
    except FileNotFoundError:
        print(f"Error: Could not find the file '{input_excel_path}'. Please check the spelling!")
        return

    # 2. Connect to Database Cache (Memoization layer)
    db_connection = setup_cache()

    # 3. Prepare 252-column delivery format
    target_columns: List[str] = [
        "MPN",
        "Brand",
        "Product Title",
        "Invoice Desc",
        "Mobile Desc",
        "Long Desc",
        "Voltage Rating",
        "Grit",
    ]
    
    # Fill the rest of the columns up to 252
    padding_columns: List[str] = [
        f"Column_{i}" for i in range(len(target_columns) + 1, 253)
    ]
    all_252_columns: List[str] = target_columns + padding_columns

    final_rows: List[Dict[str, Any]] = []

    # 4. Iterate over dataset rows
    for index, row in raw_df.iterrows():
        # Step A: Member 1 Normalization
        norm_data = member1_normalize(row)
        item_id = norm_data.get("mpn", "UNKNOWN-PART")

        # Step B: SQLite Cache Retrieval or AI Extraction
        ai_data = get_cached_result(db_connection, item_id)
        if not ai_data:
            print(f"Asking AI about part number {item_id}...")
            ai_data = member2_ai_extract(norm_data)
            save_to_cache(db_connection, item_id, ai_data)
        else:
            print(f"I remember {item_id}! Loading from memory.")

        # Extract Member 2 specific attributes safely
        voltage = ai_data.get("extracted_voltage_rating")
        grit = ai_data.get("extracted_grit")

        # Step C: Member 3 Rule Engine Builds
        title = build_title(
            brand=norm_data.get("brand"),
            series=ai_data.get("series"),
            mpn=norm_data.get("mpn"),
            item_type=ai_data.get("item_type"),
            voltage=voltage,
            grit=grit,
        )

        # Step D: Column Mapping to Schema
        mapped_row: Dict[str, Any] = {col: "" for col in all_252_columns}

        mapped_row["MPN"] = norm_data.get("mpn")
        mapped_row["Brand"] = norm_data.get("brand")
        mapped_row["Product Title"] = title
        mapped_row["Invoice Desc"] = build_invoice_desc(title)
        mapped_row["Mobile Desc"] = build_mobile_desc(title)
        
        mapped_row["Long Desc"] = build_long_desc(
            brand=norm_data.get("brand", ""),
            item_type=ai_data.get("item_type", ""),
            voltage=str(voltage) if voltage else "",
            grit=str(grit) if grit else "",
        )
        
        # Add the isolated attributes directly to their own columns
        mapped_row["Voltage Rating"] = voltage if voltage else ""
        mapped_row["Grit"] = grit if grit else ""

        final_rows.append(mapped_row)

    # 5. Export DataFrame
    print("Saving the final 252-column Excel file...")
    final_df = pd.DataFrame(final_rows, columns=all_252_columns)
    final_df.to_excel(output_excel_path, index=False)
    print(f"Finished successfully! Saved as {output_excel_path}\n")

# ==========================================
# RUN THE SCRIPT
# ==========================================
if __name__ == "__main__":
    # Allows passing the filename from the terminal
    input_file = sys.argv[1] if len(sys.argv) > 1 else "raw_input.xlsx"
    output_file = "final_delivery_format.xlsx"
    
    run_pipeline(input_file, output_file)