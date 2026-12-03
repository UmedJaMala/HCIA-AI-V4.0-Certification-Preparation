# -*- coding: utf-8 -*-
"""
MNIST Dataset Loader & Automatic Downloader (HCIA-AI V4.0 Chapter 3 Lab).
Automatically downloads the 4 official MNIST gzipped files on first run if not present locally.
"""
import os
import gzip
import pickle
import urllib.request
import numpy as np

MNIST_MIRROR = "https://ossci-datasets.s3.amazonaws.com/mnist/"

KEY_FILE = {
    'train_img': 'train-images-idx3-ubyte.gz',
    'train_label': 'train-labels-idx1-ubyte.gz',
    'test_img': 't10k-images-idx3-ubyte.gz',
    'test_label': 't10k-labels-idx1-ubyte.gz',
}

DATASET_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(DATASET_DIR, "mnist.pkl")


def _download(file_name):
    file_path = os.path.join(DATASET_DIR, file_name)
    if os.path.exists(file_path):
        return
    url = MNIST_MIRROR + file_name
    print(f"Downloading {file_name} from {url} ...")
    urllib.request.urlretrieve(url, file_path)
    print("Done")


def download_mnist():
    for v in KEY_FILE.values():
        _download(v)


def _load_label(file_name):
    file_path = os.path.join(DATASET_DIR, file_name)
    print(f"Converting {file_name} to NumPy Array ...")
    with gzip.open(file_path, 'rb') as f:
        labels = np.frombuffer(f.read(), np.uint8, offset=8)
    return labels


def _load_img(file_name):
    file_path = os.path.join(DATASET_DIR, file_name)
    print(f"Converting {file_name} to NumPy Array ...")
    with gzip.open(file_path, 'rb') as f:
        data = np.frombuffer(f.read(), np.uint8, offset=16)
    return data.reshape(-1, 784)


def init_mnist():
    download_mnist()
    dataset = {
        'train_img': _load_img(KEY_FILE['train_img']),
        'train_label': _load_label(KEY_FILE['train_label']),
        'test_img': _load_img(KEY_FILE['test_img']),
        'test_label': _load_label(KEY_FILE['test_label']),
    }
    print("Creating mnist.pkl cache ...")
    with open(SAVE_FILE, 'wb') as f:
        pickle.dump(dataset, f, -1)
    print("Done!")


def _change_one_hot_label(x):
    return np.eye(10)[x]


def load_mnist(normalize=True, flatten=True, one_hot_label=True):
    if not os.path.exists(SAVE_FILE):
        init_mnist()

    with open(SAVE_FILE, 'rb') as f:
        dataset = pickle.load(f)

    if normalize:
        for key in ('train_img', 'test_img'):
            dataset[key] = dataset[key].astype(np.float32) / 255.0

    if one_hot_label:
        dataset['train_label'] = _change_one_hot_label(dataset['train_label'])
        dataset['test_label'] = _change_one_hot_label(dataset['test_label'])

    if not flatten:
        for key in ('train_img', 'test_img'):
            dataset[key] = dataset[key].reshape(-1, 1, 28, 28)

    return (dataset['train_img'], dataset['train_label']), (dataset['test_img'], dataset['test_label'])
