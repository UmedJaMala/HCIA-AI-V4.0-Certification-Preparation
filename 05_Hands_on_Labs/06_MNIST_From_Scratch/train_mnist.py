# -*- coding: utf-8 -*-
"""
HCIA-AI V4.0 Chapter 3 Lab: Building & Optimizing a Multi-Layer Neural Network from Scratch on MNIST.
Compares SGD, Momentum, AdaGrad, and Adam optimizers across 1,000 iterations.
"""
import numpy as np
import matplotlib.pyplot as plt
from load_mnist import load_mnist
from util import smooth_curve
from multi_layer_net import MultiLayerNet
from optimizer import SGD, Momentum, AdaGrad, Adam

(x_train, t_train), (x_test, t_test) = load_mnist(normalize=True)

train_size = x_train.shape[0]
batch_size = 128
max_iterations = 1000

optimizers = {
    'SGD': SGD(),
    'Momentum': Momentum(),
    'AdaGrad': AdaGrad(),
    'Adam': Adam(),
}

networks = {}
train_loss = {}
for key in optimizers:
    networks[key] = MultiLayerNet(
        input_size=784,
        hidden_size_list=[100, 100, 100, 100],
        output_size=10,
    )
    train_loss[key] = []

for i in range(max_iterations):
    batch_mask = np.random.choice(train_size, batch_size)
    x_batch = x_train[batch_mask]
    t_batch = t_train[batch_mask]

    for key in optimizers:
        grads = networks[key].gradient(x_batch, t_batch)
        optimizers[key].update(networks[key].params, grads)
        loss = networks[key].loss(x_batch, t_batch)
        train_loss[key].append(loss)

    if i % 100 == 0:
        print(f"=========== Iteration {i} ===========")
        for key in optimizers:
            loss = networks[key].loss(x_batch, t_batch)
            print(f"  {key:<10}: {loss:.4f}")

markers = {"SGD": "o", "Momentum": "x", "AdaGrad": "s", "Adam": "D"}
x = np.arange(max_iterations)
for key in optimizers:
    plt.plot(x, smooth_curve(train_loss[key]), marker=markers[key], markevery=100, label=key)
plt.xlabel("Iterations")
plt.ylabel("Loss")
plt.ylim(0, 1)
plt.title("MNIST Optimizer Convergence Comparison")
plt.legend()
plt.show()

# Evaluate a sample image from the test set
sample_idx = 0
sample_img = x_test[sample_idx]
sample_label = t_test[sample_idx]

predicted = networks['Adam'].predict(sample_img.reshape(1, -1))
predicted_digit = int(np.argmax(predicted))
true_digit = int(sample_label if sample_label.ndim == 0 else np.argmax(sample_label))

print(f"\nSample #{sample_idx} -> True Label: {true_digit} | Predicted: {predicted_digit} (Confidence: {np.max(predicted) * 100:.2f}%)")

plt.imshow(sample_img.reshape(28, 28), cmap='gray')
plt.title(f"True: {true_digit} | Predicted: {predicted_digit}")
plt.axis('off')
plt.show()
