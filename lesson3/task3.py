from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).parent / "pokemon.csv")

print(df.head(21), "\n")
