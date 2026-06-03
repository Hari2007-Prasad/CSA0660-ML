import random
import math
def sigmoid(x):
    return 1 / (1 + math.exp(-x))
def sigmoid_derivative(x):
    return x * (1 - x)
inputs = [[0,0], [0,1], [1,0], [1,1]]
targets = [0, 1, 1, 0]
w1 = random.random()
w2 = random.random()
w3 = random.random()
w4 = random.random()
w5 = random.random()
w6 = random.random()
learning_rate = 0.5
for epoch in range(10000):
    for i in range(len(inputs)):
        x1, x2 = inputs[i]
        target = targets[i]
        h1 = sigmoid(x1*w1 + x2*w2)
        h2 = sigmoid(x1*w3 + x2*w4)
        output = sigmoid(h1*w5 + h2*w6)
        error = target - output
        d_output = error * sigmoid_derivative(output)
        d_h1 = d_output * w5 * sigmoid_derivative(h1)
        d_h2 = d_output * w6 * sigmoid_derivative(h2)
        w5 += learning_rate * d_output * h1
        w6 += learning_rate * d_output * h2
        w1 += learning_rate * d_h1 * x1
        w2 += learning_rate * d_h1 * x2
        w3 += learning_rate * d_h2 * x1
        w4 += learning_rate * d_h2 * x2
print("Testing Neural Network")
for i in range(len(inputs)):
    x1, x2 = inputs[i]
    h1 = sigmoid(x1*w1 + x2*w2)
    h2 = sigmoid(x1*w3 + x2*w4)
    output = sigmoid(h1*w5 + h2*w6)
    print(inputs[i], "->", round(output))
