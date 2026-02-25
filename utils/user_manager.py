# utils/user_manager.py
# ============================================================
# USER MANAGER - Profile & Data Management
# ============================================================
# Handles user account creation, loading, saving
# Manages user preferences, calibration data, custom gestures
# ============================================================

import os
import json
from datetime import datetime

class UserManager:
    """
    Manages user accounts and profile data.
    
    Responsibilities:
    - Create new user accounts
    - Load/save user profiles
    - Store user preferences
    - Manage calibration data
    - Track usage statistics
    """
    
    def __init__(self, users_dir="data/users"):
        """Initialize user manager."""
        self.users_dir = users_dir
        os.makedirs(users_dir, exist_ok=True)
        
        self.current_user = None
        self.current_user_data = None
        
        print(f"[UserManager] Initialized with users dir: {users_dir}")
    
    def get_all_users(self):
        """
        Get list of all existing user accounts.
        
        Returns:
        --------
        list : List of usernames (strings)
        """
        if not os.path.exists(self.users_dir):
            return []
        
        users = []
        for filename in os.listdir(self.users_dir):
            if filename.endswith('.json'):
                username = filename[:-5]  # Remove .json extension
                users.append(username)
        
        return sorted(users)
    
    def user_exists(self, username):
        """Check if a user account exists."""
        filepath = os.path.join(self.users_dir, f"{username}.json")
        return os.path.exists(filepath)
    
    def create_user(self, username, user_data):
        """
        Create a new user account.
        
        Parameters:
        -----------
        username : str
            Unique username (used as filename)
        user_data : dict
            User profile data
            
        Returns:
        --------
        bool : True if created successfully, False otherwise
        """
        if self.user_exists(username):
            print(f"[UserManager] ERROR: User '{username}' already exists")
            return False
        
        # Add metadata
        user_data['username'] = username
        user_data['created_at'] = datetime.now().isoformat()
        user_data['last_login'] = datetime.now().isoformat()
        user_data['total_sessions'] = 0
        user_data['total_messages'] = 0
        user_data['custom_gestures'] = []
        user_data['message_history'] = []
        user_data['tts_recent_messages'] = []

        
        # Save to file
        filepath = os.path.join(self.users_dir, f"{username}.json")
        
        try:
            with open(filepath, 'w') as f:
                json.dump(user_data, f, indent=2)
            
            print(f"[UserManager] Created user: {username}")
            return True
        
        except Exception as e:
            print(f"[UserManager] ERROR creating user: {e}")
            return False
    
    def load_user(self, username):
        """
        Load a user profile.
        
        Parameters:
        -----------
        username : str
            Username to load
            
        Returns:
        --------
        dict or None : User data, or None if not found
        """
        if not self.user_exists(username):
            print(f"[UserManager] ERROR: User '{username}' not found")
            return None
        
        filepath = os.path.join(self.users_dir, f"{username}.json")
        
        try:
            with open(filepath, 'r') as f:
                user_data = json.load(f)
            
            # Update last login
            user_data['last_login'] = datetime.now().isoformat()
            user_data['total_sessions'] = user_data.get('total_sessions', 0) + 1
            
            # Save updated data
            self.save_user(username, user_data)
            
            # Set as current user
            self.current_user = username
            self.current_user_data = user_data
            
            print(f"[UserManager] Loaded user: {username}")
            return user_data
        
        except Exception as e:
            print(f"[UserManager] ERROR loading user: {e}")
            return None
    
    def save_user(self, username, user_data):
        """
        Save user profile data.
        
        Parameters:
        -----------
        username : str
            Username
        user_data : dict
            User data to save
            
        Returns:
        --------
        bool : True if saved successfully
        """
        filepath = os.path.join(self.users_dir, f"{username}.json")
        
        try:
            with open(filepath, 'w') as f:
                json.dump(user_data, f, indent=2)
            
            return True
        
        except Exception as e:
            print(f"[UserManager] ERROR saving user: {e}")
            return False
    
    def update_current_user(self, updates):
        """
        Update current user's data.
        
        Parameters:
        -----------
        updates : dict
            Dictionary of fields to update
            
        Returns:
        --------
        bool : True if updated successfully
        """
        if not self.current_user or not self.current_user_data:
            print("[UserManager] ERROR: No current user loaded")
            return False
        
        # Update data
        self.current_user_data.update(updates)
        
        # Save to disk
        return self.save_user(self.current_user, self.current_user_data)
    
    def increment_message_count(self):
        """Increment total message count for current user."""
        if self.current_user_data:
            count = self.current_user_data.get('total_messages', 0)
            self.update_current_user({'total_messages': count + 1})
    
    def add_message_to_history(self, message, gesture_name):
        """
        Add a message to user's history.
        
        Parameters:
        -----------
        message : str
            Message text that was spoken
        gesture_name : str
            Name of gesture used
        """
        if not self.current_user_data:
            return
        
        history = self.current_user_data.get('message_history', [])
        
        history.append({
            'timestamp': datetime.now().isoformat(),
            'gesture': gesture_name,
            'message': message
        })
        
        # Keep only last 100 messages
        if len(history) > 100:
            history = history[-100:]
        
        self.update_current_user({'message_history': history})
    
    def get_user_summary(self, username):
        """
        Get summary information about a user.
        
        Parameters:
        -----------
        username : str
            Username
            
        Returns:
        --------
        dict : Summary information
        """
        filepath = os.path.join(self.users_dir, f"{username}.json")
        
        if not os.path.exists(filepath):
            return None
        
        try:
            with open(filepath, 'r') as f:
                user_data = json.load(f)
        except Exception as e:
            print(f"[UserManager] ERROR reading summary: {e}")
            return None
        
        return {
            'username': username,
            'name': user_data.get('name', username),
            'dominant_hand': user_data.get('dominant_hand', 'Unknown'),
            'age_group': user_data.get('age_group', 'Unknown'),
            'created_at': user_data.get('created_at', 'Unknown'),
            'last_login': user_data.get('last_login', 'Never'),
            'total_sessions': user_data.get('total_sessions', 0),
            'total_messages': user_data.get('total_messages', 0),
            'custom_gestures_count': len(user_data.get('custom_gestures', [])),
            'calibration_complete': user_data.get('calibration_complete', False)
        }
    
    def logout(self):
        """Logout current user."""
        if self.current_user:
            print(f"[UserManager] Logging out: {self.current_user}")
        
        self.current_user = None
        self.current_user_data = None
    

    def get_hand_preference(self):
        """Get current user's dominant hand preference."""
        if not self.current_user_data:
            return None
        return self.current_user_data.get('dominant_hand', 'Right')

    def get_calibration_samples(self):
        """Get current user's hand calibration samples."""
        if not self.current_user_data:
            return None
        return self.current_user_data.get('calibration_samples', [])

    def update_calibration_data(self, calibration_samples):
        """Update hand calibration data for current user."""
        if not self.current_user_data:
            return False
        
        self.current_user_data['calibration_samples'] = calibration_samples
        self.current_user_data['calibration_complete'] = True
        
        return self.save_user(
            self.current_user,
            self.current_user_data
        )

    def get_custom_gestures_for_hand(self):
        """Get custom gestures trained for user's specific hand."""
        if not self.current_user_data:
            return []
        
        return self.current_user_data.get('custom_gestures', [])

    def add_custom_gesture(self, gesture_data):
        """Add custom gesture to user's profile."""
        if not self.current_user_data:
            return False
        
        custom_gestures = self.current_user_data.get('custom_gestures', [])
        
        # Add hand info to gesture
        gesture_data['dominant_hand'] = self.get_hand_preference()
        gesture_data['trained_for_hand'] = self.get_hand_preference()
        
        custom_gestures.append(gesture_data)
        
        return self.update_current_user({
            'custom_gestures': custom_gestures
        })


# ============================================================
# TESTING
# ============================================================

if __name__ == "__main__":
    """Test user manager functionality."""
    
    print("=" * 70)
    print("TESTING USER MANAGER")
    print("=" * 70)
    
    # Create manager
    um = UserManager()
    
    # Test 1: Create a test user
    print("\n[Test 1] Creating test user...")
    test_user_data = {
        'name': 'Sarah',
        'dominant_hand': 'Right',
        'age_group': 'Adult',
        'calibration_complete': True
    }
    
    success = um.create_user('test_sarah', test_user_data)
    if success:
        print("  ✓ User created successfully")
    else:
        print("  ✗ Failed to create user")
    
    # Test 2: Get all users
    print("\n[Test 2] Getting all users...")
    users = um.get_all_users()
    print(f"  Found {len(users)} users: {users}")
    
    # Test 3: Load user
    print("\n[Test 3] Loading user...")
    loaded_data = um.load_user('test_sarah')
    if loaded_data:
        print(f"  ✓ Loaded: {loaded_data['name']}")
        print(f"  Sessions: {loaded_data['total_sessions']}")
    
    # Test 4: Update user
    print("\n[Test 4] Updating user...")
    um.increment_message_count()
    um.add_message_to_history("I need help", "HELP")
    print("  ✓ User updated")
    
    # Test 5: Get summary
    print("\n[Test 5] Getting user summary...")
    summary = um.get_user_summary('test_sarah')
    if summary:
        print(f"  Name: {summary['name']}")
        print(f"  Hand: {summary['dominant_hand']}")
        print(f"  Messages: {summary['total_messages']}")
    
    print("\n" + "=" * 70)
    print("✓ USER MANAGER TEST COMPLETE")
    print("=" * 70)
    print("\nTest user file created at: data/users/test_sarah.json")