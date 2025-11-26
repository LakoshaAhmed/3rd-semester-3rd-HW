import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import requests
from io import BytesIO

file_id = "1Z5oDZLyOvaIdhcvjVOR97KFcBSxu_QCN"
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
            print(f"File successfully read as {method_name}")
            file_loaded = True
            break
        except Exception as e:
            print(f"Failed reading as {method_name}: {e}")

    if not file_loaded:
        raise Exception("Could not read the file with any method")
    
    df['Цена'] = df['Цена'].str.replace('руб', '').str.replace(' ', '').astype(float)

    
    plt.figure(figsize=(16, 10))
    
    
    manufacturers = df['Производитель']
    
   
    colors = plt.cm.Set3(np.linspace(0, 1, len(manufacturers)))
    color_map = dict(zip(manufacturers, colors))
    
    x_pos = np.arange(len(df))
    bar_width = 0.8
    
    bars = []
    for i, (idx, row) in enumerate(df.iterrows()):
        bar = plt.bar(i, row['Цена'], 
                     width=bar_width, 
                     color=color_map[row['Производитель']],
                     label=row['Производитель'] if row['Производитель'] not in [b.get_label() for b in bars] else "")
        bars.extend(bar)
    
    plt.xlabel("Products", fontsize=12)
    plt.ylabel("Price", fontsize=12)
    plt.title("Product Prices by Manufacturer", fontsize=14, fontweight='bold')
    
 
    plt.xticks(x_pos, [name[:30] + '...' if len(name) > 30 else name for name in df['Наименование']], 
               rotation=90, ha='right', fontsize=3)
    
    
    handles = [plt.Rectangle((0,0),1,1, color=color_map[manuf]) for manuf in manufacturers]
    plt.legend(handles, manufacturers, title='Manufacturers', 
               bbox_to_anchor=(1.0, 1), loc='upper left', fontsize=10)
    
    
    
    plt.tight_layout()
    

    plt.show()
    
except Exception as e:
    print("Error:", e)



except Exception as e:
  print(" Error:", e) 
