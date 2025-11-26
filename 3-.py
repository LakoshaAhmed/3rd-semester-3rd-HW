import pandas as pd
import re
from matplotlib import pyplot as plt
from matplotlib_venn import venn3


url1 = "https://drive.google.com/file/d/17ssRCrvDLjSJZpgJ06QkePNfBMiiHO6Y/view?usp=sharing"
url2 = "https://drive.google.com/file/d/164_-VXHj6rE3L-HZg27LGDikD0VEyuM9/view?usp=sharing"
url3 = "https://drive.google.com/file/d/1Z5oDZLyOvaIdhcvjVOR97KFcBSxu_QCN/view?usp=sharing"

def drive_csv_url(drive_url):
    file_id = drive_url.split('/')[-2]
    return f"https://drive.google.com/uc?export=download&id={file_id}"

csv1 = drive_csv_url(url1)
csv2 = drive_csv_url(url2)
csv3 = drive_csv_url(url3)

df1 = pd.read_csv(csv1, encoding='utf-8', 
                 low_memory=False)
df2 = pd.read_csv(csv2, encoding='utf-8', low_memory=False)
df3 = pd.read_csv(csv3, encoding='utf-8', low_memory=False)

dfs = {'p1': df1, 'p2': df2, 'p3': df3}

def extract_medicine_params(name):
    """
    Extract key parameters from medicine name:
    - Active ingredient
    - Dosage
    - Form (tablets, cream, etc.)
    - Quantity
    """
    if pd.isna(name):
        return {}
    
    name_lower = str(name).lower()
    
    params = {}
    
    dosage_patterns = [
        r'(\d+\.?\d*)\s*мг',  
        r'(\d+\.?\d*)\s*%',   
        r'(\d+\.?\d*)\s*мкг', 
        r'(\d+\.?\d*)\s*мг/мл', 
        r'(\d+\.?\d*)\s*мкг/доза', 
    ]
    
    for pattern in dosage_patterns:
        matches = re.findall(pattern, name_lower)
        if matches:
            params['dosage'] = matches[0]
            break
    
    quantity_patterns = [
        r'№\s*(\d+)',
        r'n\s*(\d+)',
        r'(\d+)\s*шт',
        r'(\d+)\s*таб',
        r'(\d+)\s*мл',
        r'(\d+)\s*г',
    ]
    
    for pattern in quantity_patterns:
        matches = re.findall(pattern, name_lower)
        if matches:
            params['quantity'] = matches[0]
            break
    
 
    forms = ['таблетки', 'капли', 'крем', 'мазь', 'гель', 'спрей', 'раствор', 
             'аэрозоль', 'сироп', 'суспензия', 'капсулы']
    for form in forms:
        if form in name_lower:
            params['form'] = form
            break
    
    ingredient_match = re.match(r'^([^,\d]+)', name_lower)
    if ingredient_match:
        params['ingredient'] = ingredient_match.group(1).strip()
    
    return params

def create_medicine_id(name):
    params = extract_medicine_params(name)
    
    id_parts = []
    
    if 'ingredient' in params:
        id_parts.append(params['ingredient'])
    
    if 'dosage' in params:
        id_parts.append(f"{params['dosage']}")
    
    if 'form' in params:
        id_parts.append(params['form'])
    
    if 'quantity' in params:
        id_parts.append(f"{params['quantity']}")
    
    return '|'.join(id_parts) if id_parts else str(name).lower()

df1['medicine_id'] = df1['Наименование'].apply(create_medicine_id)
df2['medicine_id'] = df2['Наименование'].apply(create_medicine_id)
df3['medicine_id'] = df3['Наименование'].apply(create_medicine_id)

set1 = set(df1['medicine_id'].dropna())
set2 = set(df2['medicine_id'].dropna())
set3 = set(df3['medicine_id'].dropna())

print(f"Pharmacy 1 unique medicines: {len(set1)}")
print(f"Pharmacy 2 unique medicines: {len(set2)}")
print(f"Pharmacy 3 unique medicines: {len(set3)}")

intersection_all = set1 & set2 & set3
intersection_12 = (set1 & set2) - intersection_all
intersection_13 = (set1 & set3) - intersection_all
intersection_23 = (set2 & set3) - intersection_all
unique_1 = set1 - set2 - set3
unique_2 = set2 - set1 - set3
unique_3 = set3 - set1 - set2

print(f"\nIntersections found:")
print(f"All three pharmacies: {len(intersection_all)}")
print(f"Only Pharmacy 1 & 2: {len(intersection_12)}")
print(f"Only Pharmacy 1 & 3: {len(intersection_13)}")
print(f"Only Pharmacy 2 & 3: {len(intersection_23)}")
print(f"Only Pharmacy 1: {len(unique_1)}")
print(f"Only Pharmacy 2: {len(unique_2)}")
print(f"Only Pharmacy 3: {len(unique_3)}")

print(f"\nSample intersections:")
print("Common to all pharmacies (sample):")
for med_id in list(intersection_all)[:5]:
    print(f"  {med_id}")

print(f"\nPrice comparison for common items:")
common_items_sample = list(intersection_all)[:3]
for item_id in common_items_sample:
    price1 = df1[df1['medicine_id'] == item_id].iloc[0]['Магазин № 3'] if 'Магазин № 3' in df1.columns else 'N/A'
    price2 = df2[df2['medicine_id'] == item_id].iloc[0]['Цена'] if 'Цена' in df2.columns else 'N/A'
    price3 = df3[df3['medicine_id'] == item_id].iloc[0]['Цена'] if 'Цена' in df3.columns else 'N/A'
    
    print(f"  {item_id}:")
    print(f"    Pharmacy 1: {price1}")
    print(f"    Pharmacy 2: {price2}")
    print(f"    Pharmacy 3: {price3}")

plt.figure(figsize=(10, 8))
venn = venn3([set1, set2, set3], 
             set_labels=('Pharmacy 1', 'Pharmacy 2', 'Pharmacy 3'))

plt.title('Medicine Availability Across Pharmacies\n(Venn Diagram)', fontsize=14, fontweight='bold')
plt.annotate(f'Total unique items: {len(set1 | set2 | set3)}', 
             xy=(0.5, -0.1), xycoords='axes fraction', 
             ha='center', fontsize=10)

stats_text = f"""
Statistics:
- Pharmacy 1: {len(set1)} items
- Pharmacy 2: {len(set2)} items  
- Pharmacy 3: {len(set3)} items
- Common to all: {len(intersection_all)} items
- Total unique: {len(set1 | set2 | set3)} items
"""
plt.annotate(stats_text, xy=(-0.3, -0.2), xycoords='axes fraction', 
             ha='left', va='top', fontsize=9, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray"))

plt.tight_layout()
plt.show()

print(f"\nSample items in each category:")
print(f"\nCommon to all pharmacies:")
for item_id in list(intersection_all)[:3]:
    print(f"  - {item_id}")

print(f"\nUnique to Pharmacy 1:")
for item_id in list(unique_1)[:3]:
    print(f"  - {item_id}")

print(f"\nUnique to Pharmacy 2:")
for item_id in list(unique_2)[:3]:
    print(f"  - {item_id}")

print(f"\nUnique to Pharmacy 3:")
for item_id in list(unique_3)[:3]:
    print(f"  - {item_id}")