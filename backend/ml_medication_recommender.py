import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sentence_transformers import SentenceTransformer
from medication_embeddings import MedicationEmbeddingSystem
import re
import json
from typing import List, Dict, Tuple
import warnings
warnings.filterwarnings('ignore')

class MLMedicationRecommender:
    def __init__(self):
        """Initialize the ML-based medication recommendation system."""
        print("Initializing ML Medication Recommender...")
        self.embedding_system = MedicationEmbeddingSystem()
        self.medication_database = self.embedding_system.medication_database
        self.sentence_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.tfidf_vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.scaler = StandardScaler()
        print("ML Medication Recommender initialized successfully!")
        
    def get_embedding_info(self) -> Dict:
        """Get information about the embedding system."""
        return self.embedding_system.get_embedding_info()
    
    
    def analyze_user_text(self, text: str) -> Dict:
        """Analyze user text to extract mental health features."""
        # Extract emotional keywords
        depression_keywords = ['sad', 'depressed', 'hopeless', 'worthless', 'empty', 'numb', 'grief', 'sorrow']
        anxiety_keywords = ['anxious', 'worried', 'nervous', 'panic', 'fear', 'scared', 'overwhelmed', 'stressed']
        anger_keywords = ['angry', 'mad', 'furious', 'irritated', 'frustrated', 'rage']
        
        text_lower = text.lower()
        
        depression_score = sum(1 for word in depression_keywords if word in text_lower)
        anxiety_score = sum(1 for word in anxiety_keywords if word in text_lower)
        anger_score = sum(1 for word in anger_keywords if word in text_lower)
        
        # Calculate intensity
        total_emotional_words = depression_score + anxiety_score + anger_score
        if total_emotional_words == 0:
            intensity = 'mild'
        elif total_emotional_words <= 2:
            intensity = 'mild'
        elif total_emotional_words <= 4:
            intensity = 'moderate'
        elif total_emotional_words <= 6:
            intensity = 'severe'
        else:
            intensity = 'crisis'
        
        # Determine primary condition
        if depression_score >= anxiety_score and depression_score >= anger_score:
            primary_condition = 'depression'
        elif anxiety_score >= anger_score:
            primary_condition = 'anxiety'
        else:
            primary_condition = 'irritability'
        
        return {
            'depression_score': depression_score,
            'anxiety_score': anxiety_score,
            'anger_score': anger_score,
            'intensity': intensity,
            'primary_condition': primary_condition,
            'text_length': len(text),
            'emotional_density': total_emotional_words / max(len(text.split()), 1)
        }
    
    def get_recommendations(self, user_text: str, user_history: List[Dict] = None) -> Dict:
        """Get personalized medication recommendations using ML."""
        # Analyze user text
        analysis = self.analyze_user_text(user_text)
        
        # Create user profile
        user_profile = self._create_user_profile(analysis, user_history)
        
        # Get medication recommendations
        medication_recs = self._recommend_medications(user_profile, analysis)
        
        # Get lifestyle recommendations
        lifestyle_recs = self._recommend_lifestyle(user_profile, analysis)
        
        return {
            'medications': medication_recs,
            'lifestyle': lifestyle_recs,
            'analysis': analysis,
            'disclaimer': 'This information is for educational purposes only and should not replace professional medical advice. Always consult with a qualified healthcare provider before starting any medication.'
        }
    
    def _create_user_profile(self, analysis: Dict, user_history: List[Dict] = None) -> Dict:
        """Create a comprehensive user profile from analysis and history."""
        profile = {
            'current_condition': analysis['primary_condition'],
            'intensity': analysis['intensity'],
            'emotional_scores': {
                'depression': analysis['depression_score'],
                'anxiety': analysis['anxiety_score'],
                'anger': analysis['anger_score']
            },
            'text_characteristics': {
                'length': analysis['text_length'],
                'emotional_density': analysis['emotional_density']
            }
        }
        
        # Add historical patterns if available
        if user_history:
            profile['historical_patterns'] = self._analyze_history_patterns(user_history)
        
        return profile
    
    def _analyze_history_patterns(self, history: List[Dict]) -> Dict:
        """Analyze user's historical mental health patterns."""
        if not history:
            return {}
        
        conditions = [entry.get('mental_state', entry.get('sentiment', 'neutral')).lower() for entry in history]
        intensities = [entry.get('intensity', 'moderate').lower() for entry in history]
        
        # Most common condition
        from collections import Counter
        condition_counts = Counter(conditions)
        most_common_condition = condition_counts.most_common(1)[0][0] if condition_counts else 'neutral'
        
        # Severity trend
        intensity_scores = {'mild': 1, 'moderate': 2, 'severe': 3, 'crisis': 4}
        avg_intensity = np.mean([intensity_scores.get(i, 2) for i in intensities])
        
        return {
            'most_common_condition': most_common_condition,
            'average_intensity': avg_intensity,
            'total_entries': len(history),
            'condition_stability': len(set(conditions)) / len(conditions) if conditions else 1
        }
    
    def _recommend_medications(self, user_profile: Dict, analysis: Dict) -> List[Dict]:
        """Recommend medications based on user profile using advanced ML similarity."""
        condition = user_profile['current_condition']
        intensity = user_profile['intensity']
        
        # Create comprehensive query text
        query_text = f"{condition} {intensity} mental health treatment medication therapy"
        
        # Use the embedding system to find similar medications
        similar_meds = self.embedding_system.find_similar_medications(
            query_text, 
            n_results=5, 
            embedding_type='combined'
        )
        
        # Add recommendation reasons
        for med in similar_meds:
            med['recommendation_reason'] = self._generate_recommendation_reason(med, user_profile)
        
        return similar_meds
    
    def _recommend_lifestyle(self, user_profile: Dict, analysis: Dict) -> List[Dict]:
        """Recommend lifestyle interventions based on user profile using ML similarity."""
        condition = user_profile['current_condition']
        intensity = user_profile['intensity']
        
        # Create query for lifestyle interventions
        query_text = f"{condition} {intensity} lifestyle therapy intervention non-medication treatment"
        
        # Use embedding system for lifestyle recommendations
        similar_lifestyle = self.embedding_system.find_similar_medications(
            query_text, 
            n_results=3, 
            embedding_type='combined'
        )
        
        # Filter to only lifestyle interventions
        lifestyle_recommendations = []
        for item in similar_lifestyle:
            # Check if it's a lifestyle intervention by looking at the index
            item_idx = None
            for i, med in enumerate(self.medication_database['medications']):
                if med['name'] == item['name']:
                    item_idx = i
                    break
            
            if item_idx is None:  # It's a lifestyle intervention
                lifestyle_recommendations.append(item)
        
        # If we don't have enough lifestyle recommendations, add some from the database
        if len(lifestyle_recommendations) < 3:
            for lifestyle in self.medication_database['lifestyle_interventions'][:3-len(lifestyle_recommendations)]:
                lifestyle_copy = lifestyle.copy()
                lifestyle_copy['similarity_score'] = 0.5  # Default score
                lifestyle_recommendations.append(lifestyle_copy)
        
        # Add recommendation reasons
        for lifestyle in lifestyle_recommendations:
            lifestyle['recommendation_reason'] = self._generate_lifestyle_reason(lifestyle, user_profile)
        
        return lifestyle_recommendations
    
    def _generate_recommendation_reason(self, med: Dict, user_profile: Dict) -> str:
        """Generate explanation for medication recommendation."""
        condition = user_profile['current_condition']
        intensity = user_profile['intensity']
        
        reasons = []
        
        # Condition match
        if condition in med['indications'].lower():
            reasons.append(f"Specifically indicated for {condition}")
        
        # Intensity match
        if intensity in med['severity_levels']:
            reasons.append(f"Appropriate for {intensity} severity")
        
        # Effectiveness
        if med['effectiveness'] in ['high', 'very_high']:
            reasons.append(f"High effectiveness ({med['effectiveness']})")
        
        # Side effect profile
        if 'minimal' in med['side_effects'].lower() or 'mild' in med['side_effects'].lower():
            reasons.append("Well-tolerated with minimal side effects")
        
        return "; ".join(reasons) if reasons else "General recommendation based on your profile"
    
    def _generate_lifestyle_reason(self, lifestyle: Dict, user_profile: Dict) -> str:
        """Generate explanation for lifestyle recommendation."""
        condition = user_profile['current_condition']
        intensity = user_profile['intensity']
        
        reasons = []
        
        # Condition match
        if condition in lifestyle['indications'].lower():
            reasons.append(f"Specifically helpful for {condition}")
        
        # Safety
        if lifestyle['pregnancy_safe']:
            reasons.append("Safe for all populations")
        
        # Effectiveness
        if lifestyle['effectiveness'] in ['high', 'very_high']:
            reasons.append(f"High effectiveness ({lifestyle['effectiveness']})")
        
        # Time to effect
        if 'immediate' in lifestyle['time_to_effect'].lower():
            reasons.append("Provides immediate benefits")
        
        return "; ".join(reasons) if reasons else "Evidence-based lifestyle intervention"
