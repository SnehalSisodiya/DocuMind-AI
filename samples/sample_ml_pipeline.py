"""
Sample: Machine Learning Data Pipeline
Demonstrates complex logic flow and data transformations
"""

import numpy as np
from typing import Tuple, List
from dataclasses import dataclass


@dataclass
class DatasetStats:
    """Statistics about a dataset"""
    mean: float
    std: float
    min_val: float
    max_val: float
    size: int


class DataPreprocessor:
    """Preprocess data for machine learning"""
    
    def __init__(self, normalize: bool = True, remove_outliers: bool = True):
        self.normalize = normalize
        self.remove_outliers = remove_outliers
        self.stats = None
    
    def fit(self, data: np.ndarray) -> 'DataPreprocessor':
        """
        Fit the preprocessor to training data
        
        Args:
            data: Training data array
            
        Returns:
            Self for method chaining
        """
        self.stats = DatasetStats(
            mean=np.mean(data),
            std=np.std(data),
            min_val=np.min(data),
            max_val=np.max(data),
            size=len(data)
        )
        
        return self
    
    def transform(self, data: np.ndarray) -> np.ndarray:
        """
        Transform data using fitted parameters
        
        Args:
            data: Data to transform
            
        Returns:
            Transformed data
        """
        transformed = data.copy()
        
        # Remove outliers if enabled
        if self.remove_outliers:
            transformed = self._remove_outliers(transformed)
        
        # Normalize if enabled
        if self.normalize and self.stats:
            transformed = self._normalize(transformed)
        
        return transformed
    
    def fit_transform(self, data: np.ndarray) -> np.ndarray:
        """Fit and transform in one step"""
        self.fit(data)
        return self.transform(data)
    
    def _remove_outliers(self, data: np.ndarray) -> np.ndarray:
        """Remove outliers using IQR method"""
        q1 = np.percentile(data, 25)
        q3 = np.percentile(data, 75)
        iqr = q3 - q1
        
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        
        mask = (data >= lower_bound) & (data <= upper_bound)
        return data[mask]
    
    def _normalize(self, data: np.ndarray) -> np.ndarray:
        """Normalize data to mean=0, std=1"""
        if self.stats.std == 0:
            return data
        
        return (data - self.stats.mean) / self.stats.std


class ModelTrainer:
    """Train and evaluate ML models"""
    
    def __init__(self, model_type: str = 'linear'):
        self.model_type = model_type
        self.weights = None
        self.bias = None
        self.history = []
    
    def train(self, X: np.ndarray, y: np.ndarray, epochs: int = 100, 
              learning_rate: float = 0.01) -> None:
        """
        Train the model
        
        Args:
            X: Feature matrix
            y: Target vector
            epochs: Number of training epochs
            learning_rate: Learning rate for optimization
        """
        n_features = X.shape[1] if len(X.shape) > 1 else 1
        
        # Initialize weights
        self.weights = np.random.randn(n_features)
        self.bias = 0.0
        
        # Training loop
        for epoch in range(epochs):
            # Forward pass
            predictions = self._predict_internal(X)
            
            # Calculate loss
            loss = np.mean((predictions - y) ** 2)
            
            # Backward pass (gradient descent)
            grad_w = 2 * np.mean((predictions - y)[:, np.newaxis] * X, axis=0)
            grad_b = 2 * np.mean(predictions - y)
            
            # Update weights
            self.weights -= learning_rate * grad_w
            self.bias -= learning_rate * grad_b
            
            # Record history
            self.history.append({'epoch': epoch, 'loss': loss})
            
            if epoch % 10 == 0:
                print(f"Epoch {epoch}: Loss = {loss:.4f}")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions on new data"""
        if self.weights is None:
            raise ValueError("Model not trained yet")
        
        return self._predict_internal(X)
    
    def _predict_internal(self, X: np.ndarray) -> np.ndarray:
        """Internal prediction method"""
        return np.dot(X, self.weights) + self.bias
    
    def evaluate(self, X: np.ndarray, y: np.ndarray) -> float:
        """Evaluate model performance"""
        predictions = self.predict(X)
        mse = np.mean((predictions - y) ** 2)
        rmse = np.sqrt(mse)
        
        return rmse


def create_synthetic_data(n_samples: int = 1000) -> Tuple[np.ndarray, np.ndarray]:
    """
    Create synthetic dataset for testing
    
    Args:
        n_samples: Number of samples to generate
        
    Returns:
        Tuple of (features, targets)
    """
    # Generate random features
    X = np.random.randn(n_samples, 3)
    
    # Generate targets with some noise
    true_weights = np.array([2.5, -1.3, 0.8])
    y = np.dot(X, true_weights) + np.random.randn(n_samples) * 0.1
    
    return X, y


def run_pipeline():
    """Execute the full ML pipeline"""
    print("Creating synthetic dataset...")
    X, y = create_synthetic_data(n_samples=500)
    
    # Split data
    split_idx = int(0.8 * len(X))
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    # Preprocess data
    print("Preprocessing data...")
    preprocessor = DataPreprocessor(normalize=True, remove_outliers=True)
    X_train_processed = preprocessor.fit_transform(X_train)
    X_test_processed = preprocessor.transform(X_test)
    
    # Train model
    print("Training model...")
    trainer = ModelTrainer(model_type='linear')
    trainer.train(X_train_processed, y_train, epochs=50, learning_rate=0.01)
    
    # Evaluate
    print("Evaluating model...")
    train_rmse = trainer.evaluate(X_train_processed, y_train)
    test_rmse = trainer.evaluate(X_test_processed, y_test)
    
    print(f"Train RMSE: {train_rmse:.4f}")
    print(f"Test RMSE: {test_rmse:.4f}")
    
    return trainer, preprocessor


if __name__ == "__main__":
    run_pipeline()
