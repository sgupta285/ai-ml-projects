import csv
import numpy as np
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram

def load_data(filepath):
 data = []
 with open(filepath, mode='r', encoding='utf-8') as file:
 reader = csv.DictReader(file)
 for row in reader:
 data_row = dict(row)
 data.append(data_row)
 return data

def calc_features(row):
 return np.array([
 float(row.get('Net migration', 0)),
 float(row.get('GDP ($ per capita)', 0)),
 float(row.get('Literacy (%)', 0)),
 float(row.get('Phones ()', 0)),
 float(row.get('Infant mortality ( births)', 0)),
 float(row.get('Population', 1)) 
 ])

def normalize_features(features):
 feature_matrix = np.array(features)
 means = np.mean(feature_matrix, axis=0)
 std_devs = np.std(feature_matrix, axis=0)
 normalized_features = (feature_matrix - means) / std_devs
 return list(normalized_features)

def hac(features):
 n = len(features) 

 clusters = [[i] for i in range(n)]

 distance_matrix = np.zeros((n, n))
 for i in range(n):
 for j in range(i + 1, n):
 distance_matrix[i, j] = np.linalg.norm(features[i] - features[j])
 distance_matrix[j, i] = distance_matrix[i, j]

 Z = [] 
 while len(clusters) > 1:
 min_distance = np.inf
 for i in range(len(clusters)):
 for j in range(i + 1, len(clusters)):
 if distance_matrix[clusters[i][0], clusters[j][0]] < min_distance:
 min_distance = distance_matrix[clusters[i][0], clusters[j][0]]
 cluster1_index, cluster2_index = i, j

 new_cluster = clusters[cluster1_index] + clusters[cluster2_index]
 Z.append([clusters[cluster1_index][0], clusters[cluster2_index][0], min_distance, len(new_cluster)])

 clusters.append(new_cluster)
 del clusters[max(cluster1_index, cluster2_index)]
 del clusters[min(cluster1_index, cluster2_index)]

 for i in range(len(clusters) - 1): 
 distance = np.min([distance_matrix[clusters[i][0], c] for c in new_cluster])
 distance_matrix[clusters[i][0], clusters[-1][0]] = distance
 distance_matrix[clusters[-1][0], clusters[i][0]] = distance

 return np.array(Z)

def fig_hac(Z, names):
 fig = plt.figure(figsize=(10, 8))
 dendrogram(Z, labels=names, leaf_rotation=90)
 plt.tight_layout()
 return fig

def main():
 filepath = "countries.csv" 
 loaded_data = load_data(filepath)
 
 country_names = [row['Country'] for row in loaded_data]
 features = [calc_features(row) for row in loaded_data]
 
 features_normalized = normalize_features(features)
 
 n = 10 
 Z_raw = hac(features[:n])
 Z_normalized = hac(features_normalized[:n])
 
 fig1 = fig_hac(Z_raw, country_names[:n])
 fig2 = fig_hac(Z_normalized, country_names[:n])
 plt.show() 

if __name__ == "__main__":
 main()

