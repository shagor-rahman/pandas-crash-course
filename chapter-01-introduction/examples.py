"""Chapter 1: Welcome to the World of Data Wrangling
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — Worked example (book p. 10)
df = pd.DataFrame({"Price": [100, 200]})  # Companion setup for the illustration
df['Price'] = df['Price'] * 1.10

# %% 02 — Worked example (book p. 15)
import pandas
print(pandas.__version__)

# %% 03 — Worked example (book p. 16)
import pandas as pd
import numpy as np
print("pandas:", pd.__version__)
print("NumPy:", np.__version__)

# %% 04 — In the first cell of your notebook, type (book p. 19)
import pandas as pd
