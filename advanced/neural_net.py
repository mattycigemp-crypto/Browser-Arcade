import math
import random

# A tiny neural network from scratch using standard Python math
# This is a very simplified example of a 2-layer network solving XOR

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

class SimpleNeuralNetwork:
    def __init__(self, input_nodes, hidden_nodes, output_nodes):
        # Initialize weights randomly between -1 and 1
        self.weights_ih = [[random.uniform(-1, 1) for _ in range(hidden_nodes)] for _ in range(input_nodes)]
        self.weights_ho = [[random.uniform(-1, 1) for _ in range(output_nodes)] for _ in range(hidden_nodes)]
        self.lr = 0.1 # learning rate

    def forward_propagate(self, inputs):
        # Hidden layer
        hidden_inputs = [sum(inputs[i] * self.weights_ih[i][j] for i in range(len(inputs))) for j in range(len(self.weights_ih[0]))]
        self.hidden_outputs = [sigmoid(x) for x in hidden_inputs]

        # Output layer
        final_inputs = [sum(self.hidden_outputs[i] * self.weights_ho[i][j] for i in range(len(self.hidden_outputs))) for j in range(len(self.weights_ho[0]))]
        self.final_outputs = [sigmoid(x) for x in final_inputs]
        return self.final_outputs

    def train(self, inputs, targets):
        self.forward_propagate(inputs)
        
        # Calculate output errors
        output_errors = [targets[i] - self.final_outputs[i] for i in range(len(targets))]
        
        # Calculate gradients for hidden to output weights
        ho_gradients = [output_errors[i] * sigmoid_derivative(self.final_outputs[i]) * self.lr for i in range(len(output_errors))]
        
        # Adjust hidden to output weights
        for i in range(len(self.weights_ho)):
            for j in range(len(self.weights_ho[i])):
                self.weights_ho[i][j] += ho_gradients[j] * self.hidden_outputs[i]

        # Calculate hidden layer errors
        hidden_errors = [sum(output_errors[j] * self.weights_ho[i][j] for j in range(len(output_errors))) for i in range(len(self.hidden_outputs))]
        
        # Calculate gradients for input to hidden weights
        ih_gradients = [hidden_errors[i] * sigmoid_derivative(self.hidden_outputs[i]) * self.lr for i in range(len(hidden_errors))]
        
        # Adjust input to hidden weights
        for i in range(len(self.weights_ih)):
            for j in range(len(self.weights_ih[i])):
                self.weights_ih[i][j] += ih_gradients[j] * inputs[i]

if __name__ == "__main__":
    # XOR dataset
    training_data = [
        ([0, 0], [0]),
        ([0, 1], [1]),
        ([1, 0], [1]),
        ([1, 1], [0])
    ]

    nn = SimpleNeuralNetwork(2, 4, 1)
    
    print("Training the neural network to learn XOR...")
    for epoch in range(10000):
        for inputs, targets in training_data:
            nn.train(inputs, targets)
            
        if epoch % 2000 == 0:
            print(f"Epoch {epoch} completed.")

    print("\nTesting the trained network:")
    for inputs, targets in training_data:
        output = nn.forward_propagate(inputs)
        print(f"Input: {inputs} -> Predicted: {output[0]:.4f} (Target: {targets[0]})")
