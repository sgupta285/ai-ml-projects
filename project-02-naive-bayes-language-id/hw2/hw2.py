import sys
import math

def get_parameter_vectors():
 '''
 This function parses e.txt and s.txt to get -dimensional multinomial
 parameter vector (characters probabilities of English and Spanish) as
 descibed in section 1.2 of the writeup

 Returns: tuple of vectors e and s
 '''
 #Implementing vectors e,s as lists (arrays) of 
 #with p[0] being the probability of 'A' and so on
 e=[0]*26
 s=[0]*26

 with open('e.txt',encoding='utf-8') as f:
 for line in f:
 #strip: removes the newline character
 #split: split the string on space character
 char,prob=line.strip().split(" ")
 #ord('E') gives the ASCII (integer) value of character 'E'
 #we then subtract it from 'A' to give array index
 #This way 'A' gets index 0 and 'Z' gets .
 e[ord(char)-ord('A')]=float(prob)
 f.close()

 with open('s.txt',encoding='utf-8') as f:
 for line in f:
 char,prob=line.strip().split(" ")
 s[ord(char)-ord('A')]=float(prob)
 f.close()

 return (e,s)

def shred(filename):
 #Using a dictionary here. You may change this to any data structure of
 #your choice such as lists (X=[]) etc. for the 
 X=dict()
 with open (filename,encoding='utf-8') as f:
 # TODO: add your code here
 X = {chr(i): 0 for i in range(65, 91)} 
 with open(filename, 'r') as f:
 for line in f:
 for char in line.upper():
 if 'A' <= char <= 'Z': 
 X[char] += 1
 return X

# Calculates X1*log(e1) and X1*log(s1)
def compute_X1_log_e1_s1(X, e, s):
 X1 = X.get('A', 0) 
 e1 = e[0] 
 s1 = s[0] 
 
 X1_log_e1 = X1 * math.log(e1) if e1 > 0 else 0
 X1_log_s1 = X1 * math.log(s1) if s1 > 0 else 0
 return X1_log_e1, X1_log_s1 

# Calculates log probabilities for English and Spanish
def calculate_log_probability(counts, e, s):
 list_values = list(counts.values()) 
 total_english = 0.0
 total_spanish = 0.0
 for i in range(len(e)): 
 if e[i] > 0: total_english += list_values[i] * math.log(e[i])
 if s[i] > 0: total_spanish += list_values[i] * math.log(s[i])
 f_of_english = math.log(0.6) + total_english
 f_of_spanish = math.log(0.4) + total_spanish
 return round(f_of_english, 4), round(f_of_spanish, 4)

# Computes conditional probability of English using bayes theoram
def compute_conditional_probabilities(log_prob_eng, log_prob_spa):
 if log_prob_spa - log_prob_eng > 100:
 return 0
 elif log_prob_spa - log_prob_eng < -100:
 return 1
 else:
 return 1 / (1 + math.exp(log_prob_spa - log_prob_eng))

def main():
 e, s = get_parameter_vectors()
 X = shred('letter.txt') 
 log_prob_eng, log_prob_spa = calculate_log_probability(X, e, s)
 
 #Print Q1
 print("Q1")
 for char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
 print(f"{char} {X.get(char, 0)}")
 
 # Print Q2
 X1_log_e1, X1_log_s1 = compute_X1_log_e1_s1(X, e, s)
 print("\nQ2")
 print(f"{X1_log_e1:.4f}")
 print(f"{X1_log_s1:.4f}")

 #Print Q3
 print("\nQ3")
 print(f"{log_prob_eng:.4f}")
 print(f"{log_prob_spa:.4f}")
 
 #Print Q4
 P_eng_given_X = compute_conditional_probabilities(log_prob_eng, log_prob_spa)
 print("\nQ4")
 print(f"{P_eng_given_X:.4f}")

if __name__ == "__main__":
 main()

# TODO: add your code here for the 
# You are free to implement it as you wish!
# Happy Coding!