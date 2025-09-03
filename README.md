# Deep Learning Journey

Welcome to my deep learning journey! This repository documents my exploration and implementation of various deep learning models and concepts. As I progress through different projects and experiments, I'll be sharing my learnings, code, and insights here.

## Current Project: Simple GAN Implementation

### GAN Implementation
This project implements a Generative Adversarial Network (GAN) in PyTorch to generate handwritten digits from the MNIST dataset. The GAN consists of two neural networks: a Generator that creates 28x28 digit images from random noise using transposed convolutions, and a Discriminator that classifies images as real or fake. The model leverages PyTorch's DataLoader for efficient data handling, supports GPU acceleration, and includes visualization tools. Training alternates between optimizing the discriminator to better identify real vs. generated images and training the generator to produce more convincing fakes, with progress tracked through saved output samples. To get started, install the required packages (Python 3.x, PyTorch, TorchVision, NumPy, Matplotlib) and run the Jupyter notebook `simple_GAN_training.ipynb`.



## Contributing

Feel free to submit issues and enhancement suggestions. If you'd like to contribute, please fork the repository and create a pull request.

## License

This project is open source and available under the [MIT License](LICENSE).
