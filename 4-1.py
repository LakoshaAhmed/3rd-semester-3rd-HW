import re
from itertools import combinations
import numpy as np
import matplotlib.pyplot as plt
from matplotlib_venn import venn2

def generate_ngrams(text, n):
    text = re.sub(r'[^\w\s-]', ' ', text.lower())
    words = text.split()
    if len(words) < n:
        return set()
    return set([' '.join(words[i:i+n]) for i in range(len(words) - n + 1)])

def calculate_similarity(set1, set2):
    if not set1 and not set2:
        return 0
    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))
    return intersection / union if union > 0 else 0

def analyze_ngrams(drug_names, n_values, thresholds):
    results = {}
    
    for n in n_values:
        ngram_sets = {}
        for i, drug in enumerate(drug_names):
            ngram_sets[i] = generate_ngrams(drug, n)
        
        similarity_matrix = np.zeros((len(drug_names), len(drug_names)))
        drug_pairs = list(combinations(range(len(drug_names)), 2))
        
        for i, j in drug_pairs:
            similarity = calculate_similarity(ngram_sets[i], ngram_sets[j])
            similarity_matrix[i, j] = similarity
            similarity_matrix[j, i] = similarity
        
        threshold_results = {}
        for threshold in thresholds:
            coincident_pairs = []
            for i, j in drug_pairs:
                if similarity_matrix[i, j] >= threshold:
                    coincident_pairs.append((i, j))
            
            threshold_results[threshold] = {
                'coincident_pairs': coincident_pairs,
                'similarity_matrix': similarity_matrix.copy()
            }
        
        results[n] = threshold_results
    
    return results

def calculate_precision(results, n_values, thresholds):
    precision_results = {}
    
    for n in n_values:
        precision_results[n] = {}
        for threshold in thresholds:
            if n not in results or threshold not in results[n]:
                continue
            
            drug_pairs = list(combinations(range(len(drug_names)), 2))
            y_true = [1 if i == j-1 else 0 for i, j in drug_pairs]
            y_pred = []
            
            for i, j in drug_pairs:
                similarity = results[n][threshold]['similarity_matrix'][i, j]
                y_pred.append(1 if similarity >= threshold else 0)
            
            true_positives = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
            false_positives = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
            
            precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
            precision_results[n][threshold] = precision
    
    return precision_results

def plot_results(precision_results, n_values, thresholds):
    plt.figure(figsize=(10, 6))
    
    for n in n_values:
        precisions = [precision_results[n][t] for t in thresholds]
        plt.plot(thresholds, precisions, marker='o', label=f'n={n}')
    
    plt.xlabel('Threshold')
    plt.ylabel('Precision')
    plt.title('Precision vs Threshold for Different n')
    plt.legend()
    plt.grid(True)
    plt.show()

drug_names = [
    "Эспа-Бастин",
    "Итраконазол", 
    "Нозефрин спрей назальный",
    "Левоцетиризин-Вертекс",
    "Аллергостин"
]

n_values = [1, 2, 3]
thresholds = [0.1, 0.3, 0.5, 0.7, 0.9]

results = analyze_ngrams(drug_names, n_values, thresholds)
precision_results = calculate_precision(results, n_values, thresholds)
plot_results(precision_results, n_values, thresholds)

print("Precision Results:")
for n in n_values:
    for threshold in thresholds:
        print(f"n={n}, threshold={threshold}: precision={precision_results[n][threshold]:.3f}")