# utils/hand_adaptive_model_builder.py

# ============================================================
# HAND-ADAPTIVE MODEL BUILDER
# ============================================================
#
# Builds personalized ML models that:
# - Train on user's hand (L/R/Both)
# - Normalize gestures for user's hand characteristics
# - Combine basic + custom gestures
# - Store hand-specific model data
#
# ============================================================

import numpy as np
import os
import json
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
from utils.hand_normalizer import HandNormalizer

class HandAdaptiveModelBuilder:
    """Build hand-adaptive ML models for users."""
    
    def __init__(self, base_model_path='models/gesture_models/basic_model.pkl'):
        """Initialize builder with base model."""
        self.base_model_path = base_model_path
        self.base_model_data = None
        self.base_gestures = []
        
        self._load_base_model()
    
    def _load_base_model(self):
        """Load base model."""
        try:
            self.base_model_data = joblib.load(self.base_model_path)
            self.base_gestures = list(self.base_model_data['gestures'])
            print(f"[HandAdaptiveBuilder] Base model loaded: {self.base_gestures}")
        except Exception as e:
            print(f"[HandAdaptiveBuilder] ERROR loading base model: {e}")
    
    def _load_base_training_data(self):
        """Load base gesture training data."""
        print("[HandAdaptiveBuilder] Loading base gesture training data...")
        
        data_dir = "data/gesture_samples"
        X = []
        y = []
        
        if not os.path.exists(data_dir):
            print(f"[HandAdaptiveBuilder] ERROR: Data directory not found")
            return None, None
        
        for gesture in self.base_gestures:
            gesture_path = os.path.join(data_dir, gesture)
            
            if not os.path.exists(gesture_path):
                continue
            
            files = [f for f in os.listdir(gesture_path) if f.endswith('.json')]
            
            for file in files:
                filepath = os.path.join(gesture_path, file)
                try:
                    with open(filepath, 'r') as f:
                        data = json.load(f)
                        landmarks = data.get('landmarks', [])
                        
                        if len(landmarks) == 63:
                            X.append(landmarks)
                            y.append(gesture)
                except Exception as e:
                    continue
        
        print(f"[HandAdaptiveBuilder] Loaded {len(X)} base samples")
        
        return np.array(X, dtype=np.float32) if X else None, y if X else None
    

    def _get_custom_training_data(self, user_data):
        """Extract custom gesture data, mirroring for Both-hand users."""
        import numpy as np   # ← MOVED TO TOP OF METHOD, not inside if block
        print("[HandAdaptiveBuilder] Extracting custom gesture data...")

        custom_gestures = user_data.get('custom_gestures', [])
        dominant_hand = user_data.get('dominant_hand', 'Right')
        X = []
        y = []

        for gesture in custom_gestures:
            gesture_name = gesture.get('name', 'UNKNOWN')
            samples = gesture.get('samples', [])

            for sample in samples:
                if len(sample) == 63:
                    X.append(sample)
                    y.append(gesture_name)

                    # Mirror for Both-hand users
                    if dominant_hand.lower() == 'both':
                        arr = np.array(sample).reshape(21, 3)
                        mirrored = arr.copy()
                        mirrored[:, 0] = 1.0 - mirrored[:, 0]
                        X.append(mirrored.flatten().tolist())
                        y.append(gesture_name)

        print(f"[HandAdaptiveBuilder] Loaded {len(X)} custom samples")
        return np.array(X, dtype=np.float32) if X else None, y if X else None
   
    def build_hand_adaptive_model(self, user_data, user_manager):
        """
        Build hand-adaptive model for user.
        
        Incorporates:
        - User's dominant hand choice
        - Hand calibration samples
        - Custom gestures trained for that hand
        """
        print("\n" + "="*70)
        print("[HandAdaptiveBuilder] BUILDING HAND-ADAPTIVE MODEL")
        print("="*70)
        
        # Get user's hand preference
        dominant_hand = user_data.get('dominant_hand', 'Right')
        calibration_samples = user_data.get('calibration_samples', [])
        
        print(f"[HandAdaptiveBuilder] Dominant hand: {dominant_hand}")
        print(f"[HandAdaptiveBuilder] Calibration samples: {len(calibration_samples)}")
        
        # Create normalizer
        normalizer = HandNormalizer(dominant_hand, calibration_samples)
        
        # Load base training data
        base_X, base_y = self._load_base_training_data()
        
        if base_X is None:
            print("[HandAdaptiveBuilder] ERROR: No base training data")
            return self.base_model_data
        
        # Normalize base data for user's hand
        print("[HandAdaptiveBuilder] Normalizing base training data...")
        base_X_normalized = np.array([
            normalizer.normalize(sample) for sample in base_X
        ])
        
        # Get custom training data
        custom_X, custom_y = self._get_custom_training_data(user_data)
        
        # Combine datasets
        if custom_X is not None and len(custom_X) > 0:
            print(f"[HandAdaptiveBuilder] Normalizing {len(custom_X)} custom samples...")
            custom_X_normalized = np.array([
                normalizer.normalize(sample) for sample in custom_X
            ])
            
            X_combined = np.vstack([base_X_normalized, custom_X_normalized])
            y_combined = base_y + custom_y
            
            print(f"[HandAdaptiveBuilder] Total combined samples: {len(X_combined)}")
        else:
            X_combined = base_X_normalized
            y_combined = base_y
            print("[HandAdaptiveBuilder] Using base samples only")
        
        # Train model
        print("[HandAdaptiveBuilder] Training Random Forest model...")
        model = RandomForestClassifier(
            n_estimators=100,
            max_depth=20,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
        
        model.fit(X_combined, y_combined)
        
        # Calculate accuracy
        accuracy = model.score(X_combined, y_combined)
        
        # Get unique gestures
        unique_gestures = sorted(list(set(y_combined)))
        
        print(f"[HandAdaptiveBuilder] Model trained!")
        print(f"[HandAdaptiveBuilder] Recognized gestures: {len(unique_gestures)}")
        print(f"[HandAdaptiveBuilder] Training accuracy: {accuracy*100:.2f}%")
        
        # Create model data
        model_data = {
            'model': model,
            'gestures': unique_gestures,
            'accuracy': accuracy,
            'dominant_hand': dominant_hand,
            'normalizer': normalizer,
            'normalizer_info': normalizer.get_hand_info(),
            'base_count': len(set(base_y)),
            'custom_count': len(set(custom_y)) if custom_y and len(custom_y) > 0 else 0,
            'total_samples': len(X_combined)
        }
        
        # Save model
        username = user_manager.current_user
        model_path = f'models/gesture_models/{username}_hand_adaptive_model.pkl'
        
        os.makedirs('models/gesture_models', exist_ok=True)
        
        try:
            joblib.dump(model_data, model_path)
            print(f"[HandAdaptiveBuilder] Model saved: {model_path}")
        except Exception as e:
            print(f"[HandAdaptiveBuilder] ERROR saving model: {e}")
        
        print("="*70 + "\n")
        
        return model_data