import pandas as pd
import os

def load_and_sanitize(source_path, output_path):
    """Loads, sanitizes, and saves the dataset."""
    try:
        df = pd.read_csv(source_path)
        if 'Player' not in df.columns:
            print("Error: 'Player' column not found in source data.")
            return None
        
        player_names = df['Player'].unique()
        # Create consistent anonymous identifiers
        name_mapping = {name: f"Player {chr(65 + i)}" for i, name in enumerate(player_names)}
        
        df['Player'] = df['Player'].map(name_mapping)
        df.to_csv(output_path, index=False)
        print(f"Sanitized data saved to {output_path}")
        return df
    except FileNotFoundError:
        print(f"Error: Source data file not found at '{source_path}'")
        return None