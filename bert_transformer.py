import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

import pandas as pd
import numpy as np
import torch
from transformers import DistilBertModel, DistilBertTokenizer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.base import BaseEstimator, TransformerMixin



# --- 0.2 CUSTOM TRANSFORMER FOR BERT ---

class BERTTransformer(BaseEstimator, TransformerMixin):
    """
    Custom transformer to generate BERT embeddings for text data.
    """
    # FIX: model_name must be an attribute for sklearn to inspect
    def __init__(self, model_name='distilbert-base-uncased', max_length=128):
        # 1. FIX: Set model_name as an attribute
        self.model_name = model_name
        self.max_length = max_length

        # 2. Load model components
        self.tokenizer = DistilBertTokenizer.from_pretrained(self.model_name)
        self.model = DistilBertModel.from_pretrained(self.model_name)
        self.model.eval()

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        # Ensure X is the log_text column (pandas Series)
        if isinstance(X, pd.DataFrame):
            # Accesses the first column, assumed to be 'log_text'
            text_data = X.iloc[:, 0].tolist()
        elif isinstance(X, pd.Series):
            text_data = X.tolist()
        else:
            text_data = list(X)

        # Tokenize the input text
        encoded_input = self.tokenizer(
            text_data,
            padding=True,
            truncation=True,
            max_length=self.max_length,
            return_tensors='pt'
        )

        # Generate embeddings (vectors)
        with torch.no_grad():
            output = self.model(**encoded_input)

        # Use the [CLS] token's hidden state (the first token) as the sentence embedding
        embeddings = output.last_hidden_state[:, 0, :].numpy()

        return embeddings