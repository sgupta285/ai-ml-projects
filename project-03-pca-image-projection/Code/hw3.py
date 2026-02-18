from scipy.linalg import eigh
import numpy as np
import matplotlib.pyplot as plt

def load_and_center_dataset(filename):
 dataset = np.load(filename)
 
 mean = np.mean(dataset, axis=0)
 
 dataset_centered = dataset - mean
 
 return dataset_centered
 raise NotImplementedError

def get_covariance(dataset):
 covariance_matrix = np.dot(dataset.T, dataset) / (dataset.shape[0] - 1)
 return covariance_matrix
 raise NotImplementedError

def get_eig(S, m):
 eigenvalues, eigenvectors = eigh(S)
 
 idx = np.argsort(eigenvalues)[::-1]
 eigenvalues = eigenvalues[idx]
 eigenvectors = eigenvectors[:, idx]
 
 largest_eigenvalues = eigenvalues[:m]
 largest_eigenvectors = eigenvectors[:, :m]
 
 diagonal_matrix = np.diag(largest_eigenvalues)
 
 return diagonal_matrix, largest_eigenvectors
 raise NotImplementedError

def get_eig_prop(S, prop):
 eigenvalues, eigenvectors = eigh(S)
 
 norm_eigenvalues = eigenvalues / np.sum(eigenvalues)
 
 cumsum_eigenvalues = np.cumsum(norm_eigenvalues[::-1])
 
 num_components = np.argmax(cumsum_eigenvalues >= prop) + 1
 
 selected_eigenvalues = eigenvalues[-num_components:][::-1]
 selected_eigenvectors = eigenvectors[:, -num_components:][:, ::-1]
 
 diagonal_matrix = np.diag(selected_eigenvalues)
 
 return diagonal_matrix, selected_eigenvectors
 raise NotImplementedError

def project_image(image, U):
 projected = U.T @ image
 
 reconstructed = U @ projected
 
 return reconstructed
 raise NotImplementedError

def display_image(orig, proj):
 orig_img = orig.reshape(64, 64) if orig.ndim != 2 else orig
 proj_img = proj.reshape(64, 64) if proj.ndim != 2 else proj

 # Create a figure with two subplots
 fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3))

 # Display the original image
 im1 = ax1.imshow(orig_img, cmap='gray', aspect='equal')
 ax1.set_title('Original')
 fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)

 # Display the projected image
 im2 = ax2.imshow(proj_img, cmap='gray', aspect='equal')
 ax2.set_title('Projection')
 fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)

 # Adjust layout
 plt.tight_layout()

 # Return the figure and axes for further manipulation
 return fig, ax1, ax2
 raise NotImplementedError
