# Hands-on Laboratory Experiments (`05_Hands_on_Labs/`)

> [!NOTE]
> **HCIA-AI V4.0 Preparation Suite · v2.1 (Dec 2026)**  
> Runnable, self-contained implementations of the Machine Learning, Deep Learning from Scratch, and PyTorch Computer Vision experiments aligned with [`01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Lab_Guide.pdf`](../01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Lab_Guide.pdf).

## Directory Contents

### Machine Learning Notebooks (`Scikit-Learn` & `NumPy`)
- [`01_Linear_Regression.ipynb`](./01_Linear_Regression.ipynb) — Simple linear regression using Scikit-Learn (`LinearRegression`).
- [`02_Linear_Regression_Expansion_Experiment.ipynb`](./02_Linear_Regression_Expansion_Experiment.ipynb) — Vectorized NumPy batch gradient descent on [`./data/lr2_data.txt`](./data/lr2_data.txt).
- [`03_Logistic_Regression.ipynb`](./03_Logistic_Regression.ipynb) — Feature scaling (`StandardScaler`) and binary classification (`predict` / `predict_proba`).
- [`04_Decision_Tree.ipynb`](./04_Decision_Tree.ipynb) — Entropy-based ID3 decision tree induction on [`./data/tennis.txt`](./data/tennis.txt).
- [`05_K-means_Clustering.ipynb`](./05_K-means_Clustering.ipynb) — Unsupervised $k$-means clustering comparing $k = 3$ and $k = 4$ partitions.

### Deep Learning from Scratch (`06_MNIST_From_Scratch/`)
- Pure NumPy 5-layer neural network (`multi_layer_net.py`, `layers.py`, `optimizer.py`) benchmarking `SGD`, `Momentum`, `AdaGrad`, and `Adam` on MNIST.
- Run:
  ```bash
  cd 06_MNIST_From_Scratch
  python train_mnist.py
  ```
  *(Automatically downloads MNIST `.gz` files on first run if not already present locally.)*

### PyTorch ResNet-50 Flower Vision (`07_GullNas_Flower_Vision/`)
- [`HCIA_AI_ResNet50_Flower_Lab.ipynb`](./07_GullNas_Flower_Vision/HCIA_AI_ResNet50_Flower_Lab.ipynb) — Official from-scratch ResNet-50 `BottleNeck` lab notebook.
- [`train_resnet50.py`](./07_GullNas_Flower_Vision/train_resnet50.py) & [`app.py`](./07_GullNas_Flower_Vision/app.py) — Transfer-learning training pipeline and Flask web UI across 5 flower classes (*Daisy, Dandelion, Roses, Sunflowers, Tulips*).
- Run:
  ```bash
  cd 07_GullNas_Flower_Vision
  pip install -r requirements.txt
  python train_resnet50.py   # Downloads dataset and trains resnet50.pth if not present locally
  python app.py              # Launches web UI at http://127.0.0.1:5000
  ```

### Shared Datasets (`data/`)
- [`data/lr2_data.txt`](./data/lr2_data.txt) — Tabular dataset for Lab 02 gradient descent.
- [`data/tennis.txt`](./data/tennis.txt) — Play Tennis dataset for Lab 04 ID3 decision tree.
