import numpy as np
from sklearn.metrics.pairwise import euclidean_distances
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

from collections import Counter

# EXERCISE 1
print("-------------------------------------- EXERCISE 1 --------------------------------------")
print("----------------------------------- NEAREST NEIGHBORS ----------------------------------")
def TNN(X, Y) -> dict|float :
    dist_matrix = euclidean_distances(X, X)
    
    # Fill with infinity to avoid comparing a point with itself
    np.fill_diagonal(dist_matrix, np.inf)
    
    # For each row (point), find the index of the minimum distance
    # this gives us the index of the "nearest neighbor" for every point
    nn_indices = np.argmin(dist_matrix, axis=1)
    
    # Map those indices to their actual labels in Y
    predictions = Y[nn_indices]
    
    # Calculate Accuracy
    accuracy = np.mean(predictions == Y)
    
    d = {i: pred for i, pred in enumerate(predictions)}

    return d, accuracy

def kTNN(X, Y, k) -> dict|float:
    dist_matrix = euclidean_distances(X, X)
    
    np.fill_diagonal(dist_matrix, np.inf)
    
    # For each point, find the indexes of the k minimum distances
    knn_indices = np.argsort(dist_matrix, axis=1)[:, :k]
    
    # Map those indices to their labels in Y
    k_labels = Y[knn_indices]
    predictions = np.array([Counter(row).most_common(1)[0][0] for row in k_labels])
    # Calculate Accuracy
    accuracy = np.mean(predictions == Y)
    
    d = {i: pred for i, pred in enumerate(predictions)}

    return d, accuracy

                
iris = load_iris()
X = iris.data
Y = iris.target

predictions, accuracy = TNN(X,Y)
print("Question 3\n")
print("Predictions: ", predictions)
print("\nAccuracy: ", accuracy)



# 1. Initialize the model (k=3)
knn1 = KNeighborsClassifier(n_neighbors=1)
# 2. Fit the model (Learning phase)
knn1.fit(X, Y)
# 3. Predict
predictions = knn1.predict(X)
# 4. Evaluate
print(f"Question 4: KNN\nAccuracy for k=1: {accuracy_score(Y, predictions):.2f}")


knn5 = KNeighborsClassifier()
knn5.fit(X, Y)
predictions = knn5.predict(X)
print(f"Accuracy for k=5: {accuracy_score(Y, predictions):.2f}")



print(f"Question 5: Modified TNN\n")
print("\n")
predictions, accuracy = kTNN(X,Y, 2)
print("K = ", 2)
print("Predictions: ", predictions)
print("Accuracy: ", accuracy)
print("\n")

predictions, accuracy = kTNN(X,Y, 3)
print("K = ", 3)
print("Predictions: ", predictions)
print("Accuracy: ", accuracy)
print("\n")

predictions, accuracy = kTNN(X,Y, 4)
print("K = ", 4)
print("Predictions: ", predictions)
print("Accuracy: ", accuracy)
print("\n")

predictions, accuracy = kTNN(X,Y, 5)
print("K = ", 5)
print("Predictions: ", predictions)
print("Accuracy: ", accuracy)
print("\n\n")


# EXERCISE 2
print("-------------------------------------- EXERCISE 2 --------------------------------------")
print("------------------------------ NAIVE BAYESIAN CLASSIFIER -------------------------------")

import numpy as np
from sklearn import datasets

def CBN(X, Y):
    classes = np.unique(Y) 
    errors = 0
    predictions = []
    
    # Leave-One-Out Cross Validation 
    for i in range(len(X)):
        test_x = X[i]
        
        # Exclude the current point for training (Leave-One-Out)
        train_X = np.delete(X, i, axis=0)
        train_Y = np.delete(Y, i, axis=0)
        
        # 1. Calculate Priors P(wk) and Barycenters (Means) 
        priors = {}
        barycenters = {}
        for c in classes:
            X_c = train_X[train_Y == c]
            priors[c] = len(X_c) / len(train_X)
            barycenters[c] = np.mean(X_c, axis=0) 
            
        # 2. Calculate Probability for the test data 
        probs = {}
        for c in classes:
            prob_c = priors[c]
            likelihood = 1.0
            
            # Calculate P(xi/wk) for each variable (feature) 
            for j in range(len(test_x)):
                dist_to_c = np.abs(test_x[j] - barycenters[c][j])
                
                # Sum of distances to all barycenters for this specific feature j 
                sum_dists = sum([np.abs(test_x[j] - barycenters[k][j]) for k in classes])
                
                if sum_dists == 0: 
                    sum_dists = 1e-9 # Prevent division by zero
                
                # We use 1 - (dist/sum) so that a smaller distance = higher probability
                p_xi_wk = 1.0 - (dist_to_c / sum_dists)
                likelihood *= p_xi_wk
                
            # Final probability: Prior * Likelihood product 
            probs[c] = prob_c * likelihood
            
        # Assign to the most likely class 
        pred = max(probs, key=probs.get)
        predictions.append(pred)
        
        if pred != Y[i]:
            errors += 1
            
    error_rate = errors / len(X) # Calculate percentage of badly predicted labels 
    return predictions, error_rate

# Test on Iris data 
iris = datasets.load_iris() 
X = iris.data 
Y = iris.target 

preds, error = CBN(X, Y)
print(f"Manual CBN (Distance Heuristic) Error Rate: {error * 100:.2f}%")

from sklearn.naive_bayes import GaussianNB 
import numpy as np

# Initialize the Gaussian Naive Bayes classifier
gnb = GaussianNB()

# To do a fair comparison using Leave-One-Out
gnb_errors = 0
for i in range(len(X)):
    test_x = X[i].reshape(1, -1)
    train_X = np.delete(X, i, axis=0)
    train_Y = np.delete(Y, i, axis=0)
    
    gnb.fit(train_X, train_Y)
    pred = gnb.predict(test_x)
    
    if pred[0] != Y[i]:
        gnb_errors += 1

gnb_error_rate = gnb_errors / len(X)
print(f"Sklearn GaussianNB Error Rate: {gnb_error_rate * 100:.2f}%")

def GaussianCBN(X, Y):
    classes = np.unique(Y)
    errors = 0
    predictions = []
    
    for i in range(len(X)):
        test_x = X[i]
        
        train_X = np.delete(X, i, axis=0)
        train_Y = np.delete(Y, i, axis=0)
        
        priors = {}
        means = {}
        variances = {}
        
        # Calculate Mean and Variance for the Gaussian formula 
        for c in classes:
            X_c = train_X[train_Y == c]
            priors[c] = len(X_c) / len(train_X)
            means[c] = np.mean(X_c, axis=0)
            variances[c] = np.var(X_c, axis=0)
            
        probs = {}
        for c in classes:
            prob_c = priors[c]
            likelihood = 1.0
            
            for j in range(len(test_x)):
                mean = means[c][j]
                var = variances[c][j]
                
                # Gaussian probability density function formula
                exponent = np.exp(-((test_x[j] - mean) ** 2) / (2 * var))
                p_xi_wk = (1 / np.sqrt(2 * np.pi * var)) * exponent
                
                likelihood *= p_xi_wk
                
            probs[c] = prob_c * likelihood
            
        pred = max(probs, key=probs.get)
        predictions.append(pred)
        
        if pred != Y[i]:
            errors += 1
            3
    error_rate = errors / len(X)
    return predictions, error_rate

preds_gauss, error_gauss = GaussianCBN(X, Y)
print(f"Manual Gaussian CBN Error Rate: {error_gauss * 100:.2f}%")