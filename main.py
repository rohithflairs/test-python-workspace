import pandas as pd
import numpy as np

# Curated datasets are on the problem page.
# Connect to your relational/vector endpoints from the Platform panel.

def main():
    df = pd.DataFrame({
        "name": ["Alice", "Bob", "Charlie"],
        "score": [85, 92, 78],
    })
    print(df)
    display(df)                          # renders as table in App panel
    display_html(f"<b>Mean: {df['score'].mean():.1f}</b>")

if __name__ == "__main__":
    main()
