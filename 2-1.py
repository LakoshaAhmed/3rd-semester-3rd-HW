import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import requests
from io import BytesIO



file_id = "17ssRCrvDLjSJZpgJ06QkePNfBMiiHO6Y"
url = f"https://drive.google.com/uc?export=download&id={file_id}"

try:
    response = requests.get(url)
    
    file_loaded = False
    for method_name, method in [
        ('CSV UTF-8', lambda: pd.read_csv(BytesIO(response.content), encoding='utf-8')),
        ('CSV Latin-1', lambda: pd.read_csv(BytesIO(response.content), encoding='latin-1')),
        ('CSV Semicolon', lambda: pd.read_csv(BytesIO(response.content), sep=';'))
    ]:
        try:
            df = method()
            print(f" File successfully read as {method_name}")
            file_loaded = True
            break
        except Exception as e:
            print(f" Failed reading as {method_name}: {e}")

    if not file_loaded:
        raise Exception("Could not read the file with any method")

    product_names = df.iloc[:, 1]
    market1 = df.iloc[:, 2]
    market2 = df.iloc[:, 3]

    plt.figure(figsize=(12, 6))

    x_pos = np.arange(len(product_names))
    width = 5  

    plt.bar(x_pos - width/2, market1, width, label=df.columns[2])
    plt.bar(x_pos + width/2, market2, width, label=df.columns[3])

    plt.xlabel("Products")
    plt.ylabel("Prices")
    plt.title("Comparison of  Prices Between Two Markets")
    plt.xticks(x_pos, product_names,rotation=90, ha='right', fontsize=4)
    plt.legend()
    plt.tight_layout()
    plt.show()

except Exception as e:
  print(" Error:", e)   