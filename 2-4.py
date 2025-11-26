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
    
    target_product = "Акридерм, 0.05%, мазь для наружного применения, 15 г, 1 шт."
    
    product_mask = df.iloc[:, 1] == target_product
    product_row = df[product_mask]
    product_prices = product_row.iloc[0, 2:11]
    market_names = df.columns[2:11]
   
    


    plt.figure(figsize=(12, 6))

    x_pos = np.arange(len(market_names))
    width = 5  

    bars = plt.bar(market_names, product_prices, color='skyblue', edgecolor='navy')
    for bar, price in zip(bars, product_prices):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    f'{price:.2f}', ha='center', va='bottom', fontsize=9)

    plt.xlabel("Marketss")
    plt.ylabel("Prices")
    plt.title(f"Prices for '{target_product}' Across Different Markets")
    plt.xticks(x_pos, market_names, rotation=90, ha='right', fontsize=3)
    plt.legend()
    plt.tight_layout()
    plt.show()

except Exception as e:
  print(" Error:", e)   