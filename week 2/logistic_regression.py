import numpy as np

# Step 1: Understand the Dataset
# X = Exam Score
X_train = np.array([34, 45, 67, 89])
# y = Admitted (0 or 1)
y_train = np.array([0, 0, 1, 1])

# Step 2: What are w and b? (Initialize them to 0)
w = 0.0
b = 0.0

# Step 4: Define the Sigmoid function
def sigmoid(z):
    """
    Compute the sigmoid of z
    """
    # np.clip to avoid overflow in exp
    z = np.clip(z, -500, 500) 
    return 1 / (1 + np.exp(-z))

# Step 6: Compute Gradient
def compute_gradient(X, y, w, b):
    """
    Computes the gradient for logistic regression
    """
    m = X.shape[0]
    dj_dw = 0
    dj_db = 0
    
    # Step 7: Loop Through Every Example
    for i in range(m):
        # Step 8: Calculate z for One Example
        z_i = w * X[i] + b
        
        # Step 9: Apply Sigmoid
        prediction = sigmoid(z_i)
        
        # Step 10: Compute Error
        error_i = prediction - y[i]
        
        # Step 11 & 12: Accumulate Gradients
        dj_dw += error_i * X[i]
        dj_db += error_i
        
    # Step 14: Average
    dj_dw = dj_dw / m
    dj_db = dj_db / m
    
    # Step 15: Return
    return dj_db, dj_dw

# Step 16: Gradient Descent
def gradient_descent(X, y, w_in, b_in, alpha, num_iters):
    """
    Performs batch gradient descent to learn w and b.
    """
    w = w_in
    b = b_in
    
    for i in range(num_iters):
        # Calculate the gradient
        dj_db, dj_dw = compute_gradient(X, y, w, b)
        
        # Update weights and bias
        w = w - alpha * dj_dw
        b = b - alpha * dj_db
        
        # Print progress periodically
        if i % (num_iters // 10) == 0:
            print(f"Iteration {i:5d}: w = {w:.4f}, b = {b:.4f}")
            
    return w, b

if __name__ == "__main__":
    print("--- Logistic Regression from Scratch ---")
    
    # Learning rate (alpha) needs to be small because the features (exam scores) 
    # are relatively large (34-89) and not normalized.
    alpha = 0.001
    iterations = 100000

    print("Starting Gradient Descent...\n")
    w_final, b_final = gradient_descent(X_train, y_train, w, b, alpha, iterations)

    print("\n--- Training Complete ---")
    print(f"Final w = {w_final:.4f}")
    print(f"Final b = {b_final:.4f}")

    print("\n--- Predictions on Training Data ---")
    for i in range(len(X_train)):
        z = w_final * X_train[i] + b_final
        probability = sigmoid(z)
        
        # Threshold at 0.5 for class prediction
        predicted_class = 1 if probability >= 0.5 else 0
        
        print(f"Score: {X_train[i]:2d} -> Probability: {probability:.4f} | Predicted: {predicted_class} | Actual: {y_train[i]}")
