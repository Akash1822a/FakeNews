#!/usr/bin/env python
"""Simple training script to create a minimal model"""

import os
import sys
import joblib
import shutil
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

print("=" * 50)
print("FAKE NEWS DETECTION - MODEL TRAINING")
print("=" * 50)

# Create necessary directories
data_dir = Path(__file__).parent / 'data'
model_dir = Path(__file__).parent / 'model'
data_dir.mkdir(exist_ok=True)
model_dir.mkdir(exist_ok=True)

print(f"✓ Created directories")
print(f"  Data dir: {data_dir}")
print(f"  Model dir: {model_dir}")

try:
    # Import required libraries
    print("\nImporting libraries...")
    import pandas as pd
    import numpy as np
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import Pipeline
    import re
    
    print("✓ Libraries imported successfully")
    
    # Create sample dataset
    print("\nCreating sample dataset...")
    real_news = [
        "The economic report shows strong growth this quarter",
        "Scientists discover new breakthrough in renewable energy",
        "Stock market reaches new highs following positive earnings reports",
        "New government policies aim to reduce unemployment",
        "Technology sector shows innovation in artificial intelligence"
    ]
    
    fake_news = [
        "SHOCKING: Secret government conspiracy exposed with fake evidence",
        "Miracle cure cures all diseases - doctors hate this one weird trick",
        "Celebrity does normal thing - you won't believe what happens next",
        "Government controls minds with 5G towers",
        "Vaccines cause refrigerator magnets to stick to you - proof inside"
    ]
    
    # Create labels
    real_labels = [0] * len(real_news)
    fake_labels = [1] * len(fake_news)
    
    # Combine data
    all_texts = real_news + fake_news
    all_labels = real_labels + fake_labels
    
    # Create DataFrame
    df = pd.DataFrame({
        'text': all_texts,
        'label': all_labels
    })
    
    print(f"✓ Sample dataset created: {len(df)} samples")
    print(f"  Real news: {sum([1 for x in all_labels if x == 0])}")
    print(f"  Fake news: {sum([1 for x in all_labels if x == 1])}")
    
    # Create and train model
    print("\nTraining model...")
    
    # Simple pipeline
    model = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=5000, stop_words='english')),
        ('classifier', LogisticRegression(max_iter=1000, random_state=42))
    ])
    
    # Train
    model.fit(df['text'], df['label'])
    print("✓ Model trained successfully")
    
    # Save model
    model_path = model_dir / 'model.pkl'
    joblib.dump(model, str(model_path))
    print(f"✓ Model saved to: {model_path}")
    
    # Extract and save vectorizer separately (for compatibility)
    vectorizer = model.named_steps['tfidf']
    vectorizer_path = model_dir / 'vectorizer.pkl'
    joblib.dump(vectorizer, str(vectorizer_path))
    print(f"✓ Vectorizer saved to: {vectorizer_path}")
    
    print("\n" + "=" * 50)
    print("Training completed successfully!")
    print("=" * 50)
    print("\nYou can now run the Flask app with:")
    print("  cd app")
    print("  python app.py")
    
except Exception as e:
    print(f"\n✗ Error occurred: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
