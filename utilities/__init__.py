import os
import urllib.request
import zipfile

import pandas as pd


def num2str(number):
    """Convert a number to a string with 4 decimal places."""
    return str(round(number, 4))

def tokenize(text):
    return text.replace(".","").replace(",","").lower().split()

def vec2str(vector):
    return "[" + ', '.join(map(num2str, vector)) + "]"


def download_data(data_dir='ml-100k'):
    """Download MovieLens dataset"""
    try:
        if os.path.exists(data_dir):
            print(f"Data directory '{data_dir}' already exists. Skipping download.")
            return data_dir

        url = "http://files.grouplens.org/datasets/movielens/ml-100k.zip"
        zip_path = os.path.join(data_dir, "ml-100k.zip")

        try:
            urllib.request.urlretrieve(url, zip_path)
            print(f"Downloaded MovieLens dataset to '{zip_path}'")

            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(data_dir)

            os.remove(zip_path)
            print(f"Extracted MovieLens dataset to '{data_dir}'")

            return data_dir

        except Exception as e:
            print(f"Error downloading or extracting the dataset: {e}")
            return None
        
    except FileNotFoundError as e:
        print(e)
