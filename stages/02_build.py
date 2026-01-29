import pandas as pd
import os

def build_brick():
    input_path = "download/hERG_Dataset.csv"
    output_path = "brick/herg_curated.parquet"
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Read CSV
    df = pd.read_csv(input_path)
    
    # Simple cleaning if necessary
    # Ensure column names are string
    df.columns = df.columns.astype(str)
    
    # Save to parquet
    df.to_parquet(output_path, index=False)

if __name__ == "__main__":
    build_brick()
