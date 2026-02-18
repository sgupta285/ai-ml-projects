import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def read_data(filename):
 data = pd.read_csv(filename)
 return data

def visualize_data(data):
 plt.scatter(data['year'], data['days'])
 plt.xlabel('Year')
 plt.ylabel('Number of Ice Days')
 plt.title('Lake Mendota Ice Days')
 plt.savefig('plot.jpg') 

def calculate_statistics(data):
 X = np.vstack([np.ones(len(data)), data['year']]).T.astype(np.)
 Y = np.array(data['days']).reshape(-1, 1).astype(np.)
 
 XT_X = np.dot(X.T, X).astype(np.)
 XT_X_inv = np.linalg.inv(XT_X)
 XT_X_inv_XT = np.dot(XT_X_inv, X.T)
 beta_hat = np.dot(XT_X_inv_XT, Y)
 
 return X, Y, XT_X, XT_X_inv, XT_X_inv_XT, beta_hat

def predict(beta_hat, x_test=2022):
 prediction = beta_hat[0] + beta_hat[1] * x_test
 return prediction[0]

def compute_sign_beta1(beta_hat):
 sign_beta1 = np.sign(beta_hat[1])
 return sign_beta1

def solve_equation(beta_hat):
 x_star = -beta_hat[0] / beta_hat[1]
 return x_star[0]

if __name__ == "__main__":
 filename = sys.argv[1]
 data = read_data(filename)
 visualize_data(data)
 
 X, Y, XT_X, XT_X_inv, XT_X_inv_XT, beta_hat = calculate_statistics(data)
 print('Q3a:')
 print(X)
 print('Q3b:')
 print (Y.flatten())
 print('Q3c:') 
 print(XT_X)
 print('Q3d:')
 print(XT_X_inv)
 print('Q3e:')
 print(XT_X_inv_XT)
 print('Q3f:')
 print(beta_hat.flatten())
 
 prediction = predict(beta_hat)
 print('Q4: ' + str(prediction))
 
 sign_beta1 = compute_sign_beta1(beta_hat)
 sign_symbol = "<" if sign_beta1 < 0 else (">" if sign_beta1 > 0 else "=")
 print('Q5a: ' +str(sign_symbol))
 print(f'Q5b: Answer')
 
 x_star = solve_equation(beta_hat)
 print('Q6a: ' +str(x_star))
 print(f'Q6b: Answer')
