# train_model.py
# ============================================================
# TRAIN GESTURE RECOGNITION MODEL
# ============================================================
# Reads collected gesture samples and trains Random Forest classifier
# ============================================================

import os
import json
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

print("=" * 70)
print("GESTURE RECOGNITION MODEL TRAINING")
print("=" * 70)

# Configuration
DATA_DIR = "data/gesture_samples"
MODEL_DIR = "models/gesture_models"
MODEL_PATH = os.path.join(MODEL_DIR, "basic_model.pkl")

GESTURES = ["HELP", "YES", "NO", "PAIN", "THANK_YOU", "WATER", "FOOD", "MEDICINE", "TOILET"]

# Create model directory
os.makedirs(MODEL_DIR, exist_ok=True)

print("\n[1/6] Loading gesture data...")

# Load all samples
X = []  # Feature matrix (landmarks)
y = []  # Labels (gesture names)

total_samples = 0

for gesture in GESTURES:
    gesture_path = os.path.join(DATA_DIR, gesture)
    
    if not os.path.exists(gesture_path):
        print(f"  ✗ WARNING: {gesture} folder not found")
        continue
    
    files = [f for f in os.listdir(gesture_path) if f.endswith('.json')]
    
    for file in files:
        filepath = os.path.join(gesture_path, file)
        
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                landmarks = data['landmarks']
                
                # Verify landmark count
                if len(landmarks) != 63:
                    print(f"  ✗ WARNING: {file} has {len(landmarks)} landmarks (expected 63)")
                    continue
                
                X.append(landmarks)
                y.append(gesture)
                total_samples += 1
        except Exception as e:
            print(f"  ✗ ERROR reading {file}: {e}")
            continue
    
    print(f"  ✓ {gesture:12} - {len(files)} samples loaded")

print(f"\n  Total samples loaded: {total_samples}")

if total_samples < 100:
    print("\n✗ ERROR: Not enough samples to train model")
    print("  Need at least 100 samples total")
    exit(1)

# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

print(f"\n[2/6] Dataset shape: {X.shape}")
print(f"  Samples: {X.shape[0]}")
print(f"  Features per sample: {X.shape[1]}")

# Split into training and testing sets
print("\n[3/6] Splitting data (80% train, 20% test)...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

print(f"  Training samples: {len(X_train)}")
print(f"  Testing samples: {len(X_test)}")

# Train Random Forest Classifier
print("\n[4/6] Training Random Forest model...")
print("  This may take 30-60 seconds...")

model = RandomForestClassifier(
    n_estimators=100,        # Number of trees
    max_depth=20,            # Maximum tree depth
    min_samples_split=5,     # Minimum samples to split node
    min_samples_leaf=2,      # Minimum samples in leaf
    random_state=42,
    n_jobs=-1                # Use all CPU cores
)

model.fit(X_train, y_train)

print("  ✓ Model training complete")

# Test the model
print("\n[5/6] Evaluating model performance...")

# Predictions on test set
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\n  Overall Accuracy: {accuracy * 100:.2f}%")

# Detailed classification report
print("\n  Per-Gesture Performance:")
print("  " + "=" * 60)

report = classification_report(y_test, y_pred, target_names=GESTURES, output_dict=True)

for gesture in GESTURES:
    if gesture in report:
        precision = report[gesture]['precision'] * 100
        recall = report[gesture]['recall'] * 100
        f1 = report[gesture]['f1-score'] * 100
        support = int(report[gesture]['support'])
        
        print(f"  {gesture:12} - Accuracy: {f1:.1f}%  (tested on {support} samples)")

# Confusion matrix
print("\n  Confusion Matrix:")
print("  " + "=" * 60)
cm = confusion_matrix(y_test, y_pred, labels=GESTURES)

# Print header
print("  " + " " * 13 + "Predicted:")
print("  " + " " * 13, end="")
for g in GESTURES:
    print(f"{g[:4]:>5}", end="")
print()

# Print rows
for i, true_gesture in enumerate(GESTURES):
    print(f"  {true_gesture:12}", end=" ")
    for j, pred_gesture in enumerate(GESTURES):
        count = cm[i][j]
        if i == j:
            # Correct predictions (diagonal)
            print(f"{count:>5}", end="")
        else:
            # Misclassifications
            if count > 0:
                print(f"({count:>2})", end="")
            else:
                print(f"  {count:>2}", end="")
    print()

# Save the model
print("\n[6/6] Saving model...")

model_data = {
    'model': model,
    'gestures': GESTURES,
    'accuracy': accuracy,
    'feature_count': X.shape[1]
}

joblib.dump(model_data, MODEL_PATH)

print(f"  ✓ Model saved to: {MODEL_PATH}")

# Summary
print("\n" + "=" * 70)
print("MODEL TRAINING COMPLETE")
print("=" * 70)
print(f"  Final Accuracy: {accuracy * 100:.2f}%")
print(f"  Model file: {MODEL_PATH}")
print(f"  Model size: {os.path.getsize(MODEL_PATH) / 1024:.1f} KB")

if accuracy >= 0.85:
    print("\n✓✓✓ EXCELLENT ACCURACY - Model ready for use!")
    print("\nNext steps:")
    print("  1. Test model with live camera (coming next)")
    print("  2. Integrate with audio system (Day 8)")
    print("  3. Build UI (Days 10-11)")
elif accuracy >= 0.70:
    print("\n✓ GOOD ACCURACY - Model functional but could improve")
    print("\nTo improve:")
    print("  1. Collect 10-20 more samples for gestures with low accuracy")
    print("  2. Ensure gesture shapes are consistent")
elif accuracy < 0.70:
    print("\n⚠ LOW ACCURACY - Data quality issues")
    print("\nTo fix:")
    print("  1. Review gesture instructions")
    print("  2. Recollect data for problematic gestures")
    print("  3. Ensure good lighting and hand visibility")

print("\n" + "=" * 70)