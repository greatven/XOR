XOR Neural Network

My first neural network implemented from scratch using Python.

I wanted to understand how neural networks work internally, so I decided to build a small network without using libraries like PyTorch or TensorFlow.

How it works

The network consists of three neurons:

- The first neuron learns the OR operation.
- The second neuron learns the NAND operation.
- The third neuron uses their outputs to solve XOR.

Each neuron uses the sigmoid activation function.

The network is trained using gradient descent.

Result

The network successfully learned the XOR operation and correctly classified all four input combinations.

Built with

- Python
- math
