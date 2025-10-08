import numpy as np
import re
from typing import List, Dict
import warnings
warnings.filterwarnings('ignore')

class SimpleMLRecommender:
    def __init__(self):
        """Initialize a simplified ML-based medication recommendation system."""
        print("Initializing Simple ML Medication Recommender...")
        self.medication_database = self._load_medication_database()
        print("Simple ML Medication Recommender initialized successfully!")
        
    def _load_medication_database(self) -> Dict:
        """Load comprehensive medication database with detailed information."""
        return {
            'medications': [
                {
                    'name': 'Sertraline (Zoloft)',
                    'type': 'SSRI',
                    'description': 'Selective serotonin reuptake inhibitor for depression and anxiety disorders',
                    'dosage': '25-200mg daily',
                    'side_effects': 'nausea headache insomnia sexual dysfunction dry mouth weight changes',
                    'effectiveness': 'high',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'depression anxiety panic disorder ocd ptsd social anxiety',
                    'contraindications': 'maoi bipolar mania seizure disorder liver disease',
                    'mechanism': 'increases serotonin levels in brain by blocking reuptake',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'moderate',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'slow',
                    'half_life': 'long',
                    'metabolism': 'liver_cyp2c19',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'moderate'
                },
                {
                    'name': 'Fluoxetine (Prozac)',
                    'type': 'SSRI',
                    'description': 'Long-acting SSRI for depression and anxiety with minimal side effects',
                    'dosage': '20-80mg daily',
                    'side_effects': 'insomnia anxiety weight changes sexual dysfunction nausea',
                    'effectiveness': 'high',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'depression anxiety panic disorder bulimia ocd',
                    'contraindications': 'maoi bipolar mania seizure disorder liver disease',
                    'mechanism': 'increases serotonin levels in brain by blocking reuptake',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'moderate',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'high',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'slow',
                    'half_life': 'very_long',
                    'metabolism': 'liver_cyp2d6',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'moderate'
                },
                {
                    'name': 'Escitalopram (Lexapro)',
                    'type': 'SSRI',
                    'description': 'Well-tolerated SSRI for depression and generalized anxiety disorder',
                    'dosage': '10-20mg daily',
                    'side_effects': 'mild nausea dry mouth insomnia sexual dysfunction',
                    'effectiveness': 'high',
                    'time_to_effect': '1-2 weeks',
                    'indications': 'depression anxiety',
                    'contraindications': 'maoi bipolar mania',
                    'mechanism': 'increases serotonin levels in brain by blocking reuptake',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'moderate',
                    'cost_category': 'brand_only',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'moderate',
                    'half_life': 'moderate',
                    'metabolism': 'liver_cyp2c19',
                    'excretion': 'renal',
                    'protein_binding': 'moderate',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Venlafaxine (Effexor)',
                    'type': 'SNRI',
                    'description': 'Serotonin and norepinephrine reuptake inhibitor for severe depression',
                    'dosage': '75-225mg daily',
                    'side_effects': 'nausea dizziness sweating insomnia hypertension',
                    'effectiveness': 'very_high',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'depression anxiety panic disorder social anxiety',
                    'contraindications': 'maoi bipolar mania hypertension heart_disease',
                    'mechanism': 'increases serotonin and norepinephrine levels in brain',
                    'severity_levels': ['moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'high',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'high',
                    'monitoring_required': 'extensive',
                    'therapeutic_window': 'narrow',
                    'onset_speed': 'slow',
                    'half_life': 'short',
                    'metabolism': 'liver_cyp2d6',
                    'excretion': 'renal',
                    'protein_binding': 'low',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Bupropion (Wellbutrin)',
                    'type': 'NDRI',
                    'description': 'Dopamine and norepinephrine reuptake inhibitor with minimal sexual side effects',
                    'dosage': '150-450mg daily',
                    'side_effects': 'dry mouth insomnia anxiety weight loss headache',
                    'effectiveness': 'high',
                    'time_to_effect': '1-2 weeks',
                    'indications': 'depression smoking_cessation adhd seasonal_affective_disorder',
                    'contraindications': 'seizure_disorder eating_disorder bipolar_mania',
                    'mechanism': 'increases dopamine and norepinephrine levels in brain',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'low',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'moderate',
                    'therapeutic_window': 'moderate',
                    'onset_speed': 'moderate',
                    'half_life': 'long',
                    'metabolism': 'liver_cyp2b6',
                    'excretion': 'renal',
                    'protein_binding': 'low',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Alprazolam (Xanax)',
                    'type': 'Benzodiazepine',
                    'description': 'Short-acting benzodiazepine for acute anxiety and panic attacks',
                    'dosage': '0.25-4mg daily',
                    'side_effects': 'drowsiness dependence_risk memory_issues confusion',
                    'effectiveness': 'very_high',
                    'time_to_effect': '15-30 minutes',
                    'indications': 'anxiety panic_disorder agoraphobia',
                    'contraindications': 'substance_abuse respiratory_depression glaucoma',
                    'mechanism': 'enhances gaba activity in brain',
                    'severity_levels': ['severe', 'crisis'],
                    'age_groups': ['adult'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'high',
                    'withdrawal_risk': 'very_high',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'very_high',
                    'monitoring_required': 'extensive',
                    'therapeutic_window': 'narrow',
                    'onset_speed': 'very_fast',
                    'half_life': 'short',
                    'metabolism': 'liver_cyp3a4',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Mirtazapine (Remeron)',
                    'type': 'NaSSA',
                    'description': 'Atypical antidepressant with sedating properties for depression and insomnia',
                    'dosage': '15-45mg daily',
                    'side_effects': 'weight_gain drowsiness dry_mouth increased_appetite',
                    'effectiveness': 'high',
                    'time_to_effect': '1-2 weeks',
                    'indications': 'depression anxiety insomnia appetite_loss',
                    'contraindications': 'maoi bipolar_mania liver_disease',
                    'mechanism': 'blocks alpha-2 adrenergic receptors increases serotonin',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'low',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'moderate',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'moderate',
                    'half_life': 'moderate',
                    'metabolism': 'liver_cyp1a2',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Buspirone (Buspar)',
                    'type': 'Anxiolytic',
                    'description': 'Non-benzodiazepine anxiolytic for generalized anxiety disorder',
                    'dosage': '15-60mg daily',
                    'side_effects': 'dizziness nausea headache nervousness',
                    'effectiveness': 'moderate',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'anxiety',
                    'contraindications': 'severe_liver_disease',
                    'mechanism': 'partial serotonin agonist',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'very_low',
                    'withdrawal_risk': 'very_low',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'low',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'slow',
                    'half_life': 'short',
                    'metabolism': 'liver_cyp3a4',
                    'excretion': 'renal',
                    'protein_binding': 'low',
                    'bioavailability': 'low'
                }
            ],
            'lifestyle_interventions': [
                {
                    'name': 'Cognitive Behavioral Therapy (CBT)',
                    'type': 'Psychotherapy',
                    'description': 'Evidence-based therapy for depression and anxiety disorders',
                    'effectiveness': 'very_high',
                    'time_to_effect': '4-12 weeks',
                    'indications': 'depression anxiety panic_disorder ocd ptsd',
                    'mechanism': 'changes negative thought patterns and behaviors',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly', 'adolescent'],
                    'pregnancy_safe': True,
                    'addiction_potential': 'none',
                    'withdrawal_risk': 'none',
                    'cost_category': 'insurance_covered',
                    'interaction_risk': 'none',
                    'monitoring_required': 'professional',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'slow',
                    'half_life': 'permanent',
                    'metabolism': 'psychological',
                    'excretion': 'behavioral',
                    'protein_binding': 'cognitive',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Regular Exercise',
                    'type': 'Lifestyle',
                    'description': 'Physical activity for mood improvement and anxiety reduction',
                    'effectiveness': 'high',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'depression anxiety stress',
                    'mechanism': 'increases endorphins and neuroplasticity',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly', 'adolescent'],
                    'pregnancy_safe': True,
                    'addiction_potential': 'positive',
                    'withdrawal_risk': 'none',
                    'cost_category': 'free',
                    'interaction_risk': 'none',
                    'monitoring_required': 'self',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'immediate',
                    'half_life': 'ongoing',
                    'metabolism': 'physical',
                    'excretion': 'sweat',
                    'protein_binding': 'muscle',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Mindfulness Meditation',
                    'type': 'Lifestyle',
                    'description': 'Mindfulness practice for stress reduction and emotional regulation',
                    'effectiveness': 'moderate',
                    'time_to_effect': '2-6 weeks',
                    'indications': 'anxiety depression stress',
                    'mechanism': 'improves emotional regulation and awareness',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly', 'adolescent'],
                    'pregnancy_safe': True,
                    'addiction_potential': 'positive',
                    'withdrawal_risk': 'none',
                    'cost_category': 'free',
                    'interaction_risk': 'none',
                    'monitoring_required': 'self',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'immediate',
                    'half_life': 'ongoing',
                    'metabolism': 'psychological',
                    'excretion': 'behavioral',
                    'protein_binding': 'cognitive',
                    'bioavailability': 'moderate'
                },
                {
                    'name': 'Sleep Hygiene',
                    'type': 'Lifestyle',
                    'description': 'Consistent sleep schedule and quality sleep practices',
                    'effectiveness': 'high',
                    'time_to_effect': '1-2 weeks',
                    'indications': 'depression anxiety insomnia',
                    'mechanism': 'regulates circadian rhythms and mood',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly', 'adolescent'],
                    'pregnancy_safe': True,
                    'addiction_potential': 'none',
                    'withdrawal_risk': 'none',
                    'cost_category': 'free',
                    'interaction_risk': 'none',
                    'monitoring_required': 'self',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'immediate',
                    'half_life': 'ongoing',
                    'metabolism': 'circadian',
                    'excretion': 'sleep',
                    'protein_binding': 'melatonin',
                    'bioavailability': 'high'
                },
                {
                    'name': 'Social Support',
                    'type': 'Lifestyle',
                    'description': 'Building and maintaining supportive relationships',
                    'effectiveness': 'high',
                    'time_to_effect': 'immediate',
                    'indications': 'depression anxiety loneliness',
                    'mechanism': 'provides emotional support and belonging',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly', 'adolescent'],
                    'pregnancy_safe': True,
                    'addiction_potential': 'positive',
                    'withdrawal_risk': 'none',
                    'cost_category': 'free',
                    'interaction_risk': 'none',
                    'monitoring_required': 'self',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'immediate',
                    'half_life': 'ongoing',
                    'metabolism': 'social',
                    'excretion': 'emotional',
                    'protein_binding': 'relationship',
                    'bioavailability': 'high'
                }
            ]
        }
    
    def analyze_user_text(self, text: str) -> Dict:
        """Analyze user text to extract mental health features using simple NLP."""
        # Extract emotional keywords
        depression_keywords = ['sad', 'depressed', 'hopeless', 'worthless', 'empty', 'numb', 'grief', 'sorrow', 'down', 'blue', 'melancholy']
        anxiety_keywords = ['anxious', 'worried', 'nervous', 'panic', 'fear', 'scared', 'overwhelmed', 'stressed', 'tense', 'uneasy']
        anger_keywords = ['angry', 'mad', 'furious', 'irritated', 'frustrated', 'rage', 'livid', 'seething']
        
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
        """Get personalized medication recommendations using simple ML similarity."""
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
        """Recommend medications based on user profile using simple similarity matching."""
        condition = user_profile['current_condition']
        intensity = user_profile['intensity']
        
        # Create query text for matching
        query_text = f"{condition} {intensity} mental health treatment medication therapy"
        
        # Calculate similarity scores for each medication
        recommendations = []
        for med in self.medication_database['medications']:
            similarity_score = self._calculate_similarity(query_text, med, user_profile)
            med_copy = med.copy()
            med_copy['similarity_score'] = similarity_score
            med_copy['recommendation_reason'] = self._generate_recommendation_reason(med_copy, user_profile)
            recommendations.append(med_copy)
        
        # Sort by similarity score and return top 5
        recommendations.sort(key=lambda x: x['similarity_score'], reverse=True)
        return recommendations[:5]
    
    def _recommend_lifestyle(self, user_profile: Dict, analysis: Dict) -> List[Dict]:
        """Recommend lifestyle interventions based on user profile."""
        condition = user_profile['current_condition']
        intensity = user_profile['intensity']
        
        # Create query for lifestyle interventions
        query_text = f"{condition} {intensity} lifestyle therapy intervention non-medication treatment"
        
        # Calculate similarity scores for each lifestyle intervention
        recommendations = []
        for lifestyle in self.medication_database['lifestyle_interventions']:
            similarity_score = self._calculate_lifestyle_similarity(query_text, lifestyle, user_profile)
            lifestyle_copy = lifestyle.copy()
            lifestyle_copy['similarity_score'] = similarity_score
            lifestyle_copy['recommendation_reason'] = self._generate_lifestyle_reason(lifestyle_copy, user_profile)
            recommendations.append(lifestyle_copy)
        
        # Sort by similarity score and return top 3
        recommendations.sort(key=lambda x: x['similarity_score'], reverse=True)
        return recommendations[:3]
    
    def _calculate_similarity(self, query_text: str, med: Dict, user_profile: Dict) -> float:
        """Calculate similarity score between query and medication."""
        score = 0.0
        
        # Base score
        score += 0.3
        
        # Condition matching
        condition = user_profile['current_condition']
        if condition in med['indications'].lower():
            score += 0.4
        
        # Intensity matching
        intensity = user_profile['intensity']
        if intensity in med['severity_levels']:
            score += 0.3
        
        # Effectiveness bonus
        if med['effectiveness'] in ['high', 'very_high']:
            score += 0.2
        
        # Side effect penalty for high-risk medications
        if 'dependence' in med['side_effects'].lower() or 'addiction' in med['side_effects'].lower():
            if intensity in ['mild', 'moderate']:
                score -= 0.2
        
        # Crisis medications for crisis situations
        if intensity == 'crisis' and med['type'] in ['Benzodiazepine', 'Emergency']:
            score += 0.3
        
        # Normalize to 0-1 range
        return min(1.0, max(0.0, score))
    
    def _calculate_lifestyle_similarity(self, query_text: str, lifestyle: Dict, user_profile: Dict) -> float:
        """Calculate similarity score between query and lifestyle intervention."""
        score = 0.0
        
        # Base score
        score += 0.4
        
        # Condition matching
        condition = user_profile['current_condition']
        if condition in lifestyle['indications'].lower():
            score += 0.3
        
        # Effectiveness bonus
        if lifestyle['effectiveness'] in ['high', 'very_high']:
            score += 0.2
        
        # Safety bonus
        if lifestyle['pregnancy_safe']:
            score += 0.1
        
        # Normalize to 0-1 range
        return min(1.0, max(0.0, score))
    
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
        
        # Special considerations
        if med['type'] == 'SSRI' and condition == 'depression':
            reasons.append("First-line treatment for depression")
        elif med['type'] == 'Benzodiazepine' and intensity in ['severe', 'crisis']:
            reasons.append("Fast-acting for acute symptoms")
        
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
