# utils/model_builder.py

# ============================================================
# PERSONALIZED MODEL BUILDER
# ============================================================
# Builds user-specific models combining basic + custom gestures
# To be used in Phase 11 enhancement
# ============================================================

import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

class PersonalizedModelBuilder:
    """Build personalized gesture models for users."""
    
    def __init__(self, base_model_path='models/gesture_models/basic_model.pkl'):
        """Initialize builder."""
        
        self.base_model_path = base_model_path
        self.base_model_data = None
        
        try:
            self.base_model_data = joblib.load(base_model_path)
            print(f"\[ModelBuilder\] Base model loaded")
        except Exception as e:
            print(f"\[ModelBuilder\] ERROR loading base model: {e}")
    
    def build_user_model(self, user_data, output_path=None):
        """
        Build personalized model for a user.
        
        Combines:
        1. Basic gesture samples (from training)
        2. User's custom gesture samples
        
        Parameters:
        -----------
        user_data : dict
            User profile with custom_gestures array
        output_path : str
            Where to save model (optional)
        
        Returns:
        --------
        dict : Model data with model, gestures list, accuracy
        """
        
        if not self.base_model_data:
            print("\[ModelBuilder\] ERROR: No base model")
            return None
        
        # Start with base model info
        base_model = self.base_model_data['model']
        base_gestures = self.base_model_data['gestures']
        
        # For now, just return base model
        # In full implementation, you would:
        # 1. Get base gesture training data
        # 2. Get user's custom gesture samples
        # 3. Combine them
        # 4. Train new model
        # 5. Return combined model
        
        custom_gestures = user_data.get('custom_gestures', [])
        
        model_data = {
            'model': base_model,
            'gestures': base_gestures + [g['name'] for g in custom_gestures],
            'accuracy': self.base_model_data['accuracy'],
            'custom_count': len(custom_gestures)
        }
        
        # Save if path provided
        if output_path:
            try:
                joblib.dump(model_data, output_path)
                print(f"\[ModelBuilder\] Model saved: {output_path}")
            except Exception as e:
                print(f"\[ModelBuilder\] ERROR saving model: {e}")
        
        return model_data