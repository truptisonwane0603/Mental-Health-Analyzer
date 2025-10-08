import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, LabelEncoder
import re
import json
from typing import List, Dict, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class MedicationEmbeddingSystem:
    def __init__(self):
        """Initialize the medication embedding system with multiple embedding strategies."""
        self.medication_database = self._load_comprehensive_database()
        self.sentence_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.tfidf_vectorizer = TfidfVectorizer(max_features=2000, stop_words='english', ngram_range=(1, 3))
        self.scaler = StandardScaler()
        self.label_encoders = {}
        
        # Initialize embedding matrices
        self.embeddings = {}
        self._create_all_embeddings()
        
    def _load_comprehensive_database(self) -> Dict:
        """Load comprehensive medication database with rich metadata."""
        return {
            'medications': [
                # SSRIs - Depression and Anxiety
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
                    'name': 'Paroxetine (Paxil)',
                    'type': 'SSRI',
                    'description': 'SSRI specifically approved for anxiety disorders and depression',
                    'dosage': '20-50mg daily',
                    'side_effects': 'nausea drowsiness weight gain sexual dysfunction dry mouth',
                    'effectiveness': 'high',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'depression anxiety panic disorder social anxiety ptsd',
                    'contraindications': 'maoi bipolar mania',
                    'mechanism': 'increases serotonin levels in brain by blocking reuptake',
                    'severity_levels': ['mild', 'moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'high',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'high',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'moderate',
                    'onset_speed': 'slow',
                    'half_life': 'moderate',
                    'metabolism': 'liver_cyp2d6',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'moderate'
                },
                
                # SNRIs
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
                    'name': 'Duloxetine (Cymbalta)',
                    'type': 'SNRI',
                    'description': 'SNRI for depression and chronic pain conditions',
                    'dosage': '30-120mg daily',
                    'side_effects': 'nausea dry mouth fatigue constipation dizziness',
                    'effectiveness': 'high',
                    'time_to_effect': '2-4 weeks',
                    'indications': 'depression anxiety chronic_pain fibromyalgia diabetic_neuropathy',
                    'contraindications': 'maoi bipolar mania liver_disease glaucoma',
                    'mechanism': 'increases serotonin and norepinephrine levels in brain',
                    'severity_levels': ['moderate', 'severe'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'moderate',
                    'cost_category': 'brand_only',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'moderate',
                    'therapeutic_window': 'moderate',
                    'onset_speed': 'slow',
                    'half_life': 'moderate',
                    'metabolism': 'liver_cyp1a2',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'high'
                },
                
                # NDRIs
                {
                    'name': 'Bupropion (Wellbutrin)',
                    'type': 'NDRI',
                    'description': 'Dopamine and norepinephrine reuptake inhibitor with minimal sexual side effects',
                    'dosage': '150-450mg daily',
                    'side_effects': 'dry mouth insomnia anxiety weight_loss headache',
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
                
                # Benzodiazepines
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
                    'name': 'Clonazepam (Klonopin)',
                    'type': 'Benzodiazepine',
                    'description': 'Long-acting benzodiazepine for chronic anxiety disorders',
                    'dosage': '0.5-4mg daily',
                    'side_effects': 'drowsiness dependence_risk withdrawal memory_issues',
                    'effectiveness': 'very_high',
                    'time_to_effect': '1-2 hours',
                    'indications': 'anxiety panic_disorder seizure_disorder restless_legs',
                    'contraindications': 'substance_abuse respiratory_depression liver_disease',
                    'mechanism': 'enhances gaba activity in brain',
                    'severity_levels': ['severe', 'crisis'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'high',
                    'withdrawal_risk': 'very_high',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'very_high',
                    'monitoring_required': 'extensive',
                    'therapeutic_window': 'narrow',
                    'onset_speed': 'fast',
                    'half_life': 'long',
                    'metabolism': 'liver_cyp3a4',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'high'
                },
                
                # Atypical Antidepressants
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
                    'name': 'Trazodone (Desyrel)',
                    'type': 'SARI',
                    'description': 'Serotonin antagonist and reuptake inhibitor for depression and sleep',
                    'dosage': '150-400mg daily',
                    'side_effects': 'drowsiness dizziness dry_mouth headache',
                    'effectiveness': 'moderate',
                    'time_to_effect': '1-2 weeks',
                    'indications': 'depression insomnia anxiety',
                    'contraindications': 'maoi bipolar_mania heart_disease',
                    'mechanism': 'blocks serotonin receptors and reuptake',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'low',
                    'withdrawal_risk': 'low',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'moderate',
                    'half_life': 'moderate',
                    'metabolism': 'liver_cyp3a4',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'moderate'
                },
                
                # Anxiolytics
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
                },
                {
                    'name': 'Hydroxyzine (Vistaril)',
                    'type': 'Antihistamine',
                    'description': 'Antihistamine with anxiolytic properties for anxiety and sleep',
                    'dosage': '25-100mg as needed',
                    'side_effects': 'drowsiness dry_mouth blurred_vision constipation',
                    'effectiveness': 'moderate',
                    'time_to_effect': '30-60 minutes',
                    'indications': 'anxiety insomnia itching allergic_reactions',
                    'contraindications': 'glaucoma prostate_problems heart_disease',
                    'mechanism': 'blocks histamine receptors',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'very_low',
                    'withdrawal_risk': 'very_low',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'low',
                    'monitoring_required': 'basic',
                    'therapeutic_window': 'wide',
                    'onset_speed': 'fast',
                    'half_life': 'short',
                    'metabolism': 'liver_cyp2d6',
                    'excretion': 'renal',
                    'protein_binding': 'moderate',
                    'bioavailability': 'high'
                },
                
                # Beta-blockers
                {
                    'name': 'Propranolol (Inderal)',
                    'type': 'Beta-blocker',
                    'description': 'Beta-blocker for physical anxiety symptoms and performance anxiety',
                    'dosage': '10-160mg daily',
                    'side_effects': 'dizziness fatigue cold_hands depression',
                    'effectiveness': 'moderate',
                    'time_to_effect': '30-60 minutes',
                    'indications': 'anxiety panic_disorder performance_anxiety hypertension',
                    'contraindications': 'asthma heart_failure diabetes depression',
                    'mechanism': 'blocks beta-adrenergic receptors',
                    'severity_levels': ['mild', 'moderate'],
                    'age_groups': ['adult', 'elderly'],
                    'pregnancy_safe': False,
                    'addiction_potential': 'very_low',
                    'withdrawal_risk': 'moderate',
                    'cost_category': 'generic_available',
                    'interaction_risk': 'moderate',
                    'monitoring_required': 'moderate',
                    'therapeutic_window': 'moderate',
                    'onset_speed': 'fast',
                    'half_life': 'short',
                    'metabolism': 'liver_cyp2d6',
                    'excretion': 'renal',
                    'protein_binding': 'high',
                    'bioavailability': 'moderate'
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
    
    def _create_all_embeddings(self):
        """Create multiple types of embeddings for comprehensive similarity matching."""
        print("Creating medication embeddings...")
        
        # Prepare text data for embeddings
        medication_texts = []
        lifestyle_texts = []
        
        for med in self.medication_database['medications']:
            text = self._create_medication_text(med)
            medication_texts.append(text)
        
        for lifestyle in self.medication_database['lifestyle_interventions']:
            text = self._create_lifestyle_text(lifestyle)
            lifestyle_texts.append(text)
        
        all_texts = medication_texts + lifestyle_texts
        
        # 1. Sentence Transformers Embeddings
        print("Creating sentence transformer embeddings...")
        self.embeddings['sentence'] = self.sentence_model.encode(all_texts)
        
        # 2. TF-IDF Embeddings
        print("Creating TF-IDF embeddings...")
        self.embeddings['tfidf'] = self.tfidf_vectorizer.fit_transform(all_texts).toarray()
        
        # 3. Feature-based Embeddings
        print("Creating feature-based embeddings...")
        self.embeddings['features'] = self._create_feature_embeddings()
        
        # 4. Combined Embeddings
        print("Creating combined embeddings...")
        self.embeddings['combined'] = self._create_combined_embeddings()
        
        # 5. Create medication clusters
        print("Creating medication clusters...")
        self._create_medication_clusters()
        
        print("Embedding creation complete!")
    
    def _create_medication_text(self, med: Dict) -> str:
        """Create comprehensive text representation of medication."""
        text_parts = [
            med['name'],
            med['type'],
            med['description'],
            med['indications'],
            med['mechanism'],
            med['side_effects'],
            f"effectiveness_{med['effectiveness']}",
            f"severity_{'_'.join(med['severity_levels'])}",
            f"age_groups_{'_'.join(med['age_groups'])}",
            f"addiction_{med['addiction_potential']}",
            f"withdrawal_{med['withdrawal_risk']}",
            f"interaction_{med['interaction_risk']}",
            f"monitoring_{med['monitoring_required']}",
            f"onset_{med['onset_speed']}",
            f"half_life_{med['half_life']}",
            f"metabolism_{med['metabolism']}",
            f"excretion_{med['excretion']}",
            f"bioavailability_{med['bioavailability']}"
        ]
        return ' '.join(text_parts)
    
    def _create_lifestyle_text(self, lifestyle: Dict) -> str:
        """Create comprehensive text representation of lifestyle intervention."""
        text_parts = [
            lifestyle['name'],
            lifestyle['type'],
            lifestyle['description'],
            lifestyle['indications'],
            lifestyle['mechanism'],
            f"effectiveness_{lifestyle['effectiveness']}",
            f"severity_{'_'.join(lifestyle['severity_levels'])}",
            f"age_groups_{'_'.join(lifestyle['age_groups'])}",
            f"addiction_{lifestyle['addiction_potential']}",
            f"withdrawal_{lifestyle['withdrawal_risk']}",
            f"interaction_{lifestyle['interaction_risk']}",
            f"monitoring_{lifestyle['monitoring_required']}",
            f"onset_{lifestyle['onset_speed']}",
            f"half_life_{lifestyle['half_life']}",
            f"metabolism_{lifestyle['metabolism']}",
            f"excretion_{lifestyle['excretion']}",
            f"bioavailability_{lifestyle['bioavailability']}"
        ]
        return ' '.join(text_parts)
    
    def _create_feature_embeddings(self) -> np.ndarray:
        """Create numerical feature embeddings from medication properties."""
        features = []
        
        # Process medications
        for med in self.medication_database['medications']:
            feature_vector = self._extract_comprehensive_features(med)
            features.append(feature_vector)
        
        # Process lifestyle interventions
        for lifestyle in self.medication_database['lifestyle_interventions']:
            feature_vector = self._extract_lifestyle_features(lifestyle)
            features.append(feature_vector)
        
        feature_matrix = np.array(features)
        return self.scaler.fit_transform(feature_matrix)
    
    def _extract_comprehensive_features(self, med: Dict) -> List[float]:
        """Extract comprehensive numerical features from medication data."""
        features = []
        
        # Effectiveness encoding
        effectiveness_map = {'low': 1, 'moderate': 2, 'high': 3, 'very_high': 4}
        features.append(effectiveness_map.get(med['effectiveness'], 2))
        
        # Severity levels count
        features.append(len(med['severity_levels']))
        
        # Age groups count
        features.append(len(med['age_groups']))
        
        # Pregnancy safety
        features.append(1 if med['pregnancy_safe'] else 0)
        
        # Side effects count
        features.append(len(med['side_effects'].split()))
        
        # Indications count
        features.append(len(med['indications'].split()))
        
        # Time to effect (convert to days)
        time_to_effect = med['time_to_effect'].lower()
        if 'immediate' in time_to_effect:
            features.append(0)
        elif 'minutes' in time_to_effect:
            features.append(0.1)
        elif 'hours' in time_to_effect:
            features.append(1)
        elif 'weeks' in time_to_effect:
            weeks = re.findall(r'\d+', time_to_effect)
            features.append(float(weeks[0]) * 7 if weeks else 14)
        else:
            features.append(14)
        
        # Addiction potential
        addiction_map = {'very_low': 1, 'low': 2, 'moderate': 3, 'high': 4, 'very_high': 5}
        features.append(addiction_map.get(med['addiction_potential'], 2))
        
        # Withdrawal risk
        withdrawal_map = {'very_low': 1, 'low': 2, 'moderate': 3, 'high': 4, 'very_high': 5}
        features.append(withdrawal_map.get(med['withdrawal_risk'], 2))
        
        # Interaction risk
        interaction_map = {'none': 1, 'low': 2, 'moderate': 3, 'high': 4, 'very_high': 5}
        features.append(interaction_map.get(med['interaction_risk'], 2))
        
        # Monitoring required
        monitoring_map = {'none': 1, 'basic': 2, 'moderate': 3, 'extensive': 4, 'professional': 5}
        features.append(monitoring_map.get(med['monitoring_required'], 2))
        
        # Therapeutic window
        window_map = {'narrow': 1, 'moderate': 2, 'wide': 3}
        features.append(window_map.get(med['therapeutic_window'], 2))
        
        # Onset speed
        onset_map = {'very_slow': 1, 'slow': 2, 'moderate': 3, 'fast': 4, 'very_fast': 5, 'immediate': 6}
        features.append(onset_map.get(med['onset_speed'], 3))
        
        # Half life
        half_life_map = {'very_short': 1, 'short': 2, 'moderate': 3, 'long': 4, 'very_long': 5, 'ongoing': 6, 'permanent': 7}
        features.append(half_life_map.get(med['half_life'], 3))
        
        # Bioavailability
        bio_map = {'low': 1, 'moderate': 2, 'high': 3}
        features.append(bio_map.get(med['bioavailability'], 2))
        
        return features
    
    def _extract_lifestyle_features(self, lifestyle: Dict) -> List[float]:
        """Extract numerical features from lifestyle intervention data."""
        features = []
        
        # Effectiveness encoding
        effectiveness_map = {'low': 1, 'moderate': 2, 'high': 3, 'very_high': 4}
        features.append(effectiveness_map.get(lifestyle['effectiveness'], 2))
        
        # Severity levels count
        features.append(len(lifestyle['severity_levels']))
        
        # Age groups count
        features.append(len(lifestyle['age_groups']))
        
        # Pregnancy safety
        features.append(1 if lifestyle['pregnancy_safe'] else 0)
        
        # Indications count
        features.append(len(lifestyle['indications'].split()))
        
        # Time to effect (convert to days)
        time_to_effect = lifestyle['time_to_effect'].lower()
        if 'immediate' in time_to_effect:
            features.append(0)
        elif 'weeks' in time_to_effect:
            weeks = re.findall(r'\d+', time_to_effect)
            features.append(float(weeks[0]) * 7 if weeks else 14)
        else:
            features.append(14)
        
        # Addiction potential (for lifestyle, this is usually positive or none)
        addiction_map = {'none': 1, 'positive': 2}
        features.append(addiction_map.get(lifestyle['addiction_potential'], 1))
        
        # Withdrawal risk (usually none for lifestyle)
        withdrawal_map = {'none': 1, 'low': 2, 'moderate': 3, 'high': 4, 'very_high': 5}
        features.append(withdrawal_map.get(lifestyle['withdrawal_risk'], 1))
        
        # Interaction risk (usually none for lifestyle)
        interaction_map = {'none': 1, 'low': 2, 'moderate': 3, 'high': 4, 'very_high': 5}
        features.append(interaction_map.get(lifestyle['interaction_risk'], 1))
        
        # Monitoring required
        monitoring_map = {'none': 1, 'self': 2, 'basic': 3, 'moderate': 4, 'extensive': 5, 'professional': 6}
        features.append(monitoring_map.get(lifestyle['monitoring_required'], 2))
        
        # Therapeutic window (usually wide for lifestyle)
        window_map = {'narrow': 1, 'moderate': 2, 'wide': 3}
        features.append(window_map.get(lifestyle['therapeutic_window'], 3))
        
        # Onset speed
        onset_map = {'very_slow': 1, 'slow': 2, 'moderate': 3, 'fast': 4, 'very_fast': 5, 'immediate': 6}
        features.append(onset_map.get(lifestyle['onset_speed'], 3))
        
        # Half life (ongoing for lifestyle)
        half_life_map = {'very_short': 1, 'short': 2, 'moderate': 3, 'long': 4, 'very_long': 5, 'ongoing': 6, 'permanent': 7}
        features.append(half_life_map.get(lifestyle['half_life'], 6))
        
        # Bioavailability
        bio_map = {'low': 1, 'moderate': 2, 'high': 3}
        features.append(bio_map.get(lifestyle['bioavailability'], 2))
        
        return features
    
    def _create_combined_embeddings(self) -> np.ndarray:
        """Create combined embeddings from multiple sources."""
        # Normalize embeddings to same scale
        sentence_norm = self.embeddings['sentence'] / np.linalg.norm(self.embeddings['sentence'], axis=1, keepdims=True)
        tfidf_norm = self.embeddings['tfidf'] / np.linalg.norm(self.embeddings['tfidf'], axis=1, keepdims=True)
        features_norm = self.embeddings['features'] / np.linalg.norm(self.embeddings['features'], axis=1, keepdims=True)
        
        # Combine embeddings
        combined = np.hstack([
            sentence_norm * 0.4,  # 40% weight for semantic similarity
            tfidf_norm * 0.3,     # 30% weight for keyword matching
            features_norm * 0.3   # 30% weight for feature similarity
        ])
        
        return combined
    
    def _create_medication_clusters(self):
        """Create medication clusters for better organization."""
        # Use combined embeddings for clustering
        n_clusters = 8  # Adjust based on number of medications
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        self.medication_clusters = kmeans.fit_predict(self.embeddings['combined'])
        
        # Create cluster labels
        self.cluster_labels = {}
        for i, cluster in enumerate(self.medication_clusters):
            if i < len(self.medication_database['medications']):
                med_name = self.medication_database['medications'][i]['name']
                self.cluster_labels[med_name] = f"Cluster_{cluster}"
    
    def find_similar_medications(self, query_text: str, n_results: int = 5, 
                                embedding_type: str = 'combined') -> List[Dict]:
        """Find similar medications using specified embedding type."""
        if embedding_type not in self.embeddings:
            embedding_type = 'combined'
        
        # Create query embedding
        if embedding_type == 'sentence':
            query_embedding = self.sentence_model.encode([query_text])
        elif embedding_type == 'tfidf':
            query_embedding = self.tfidf_vectorizer.transform([query_text]).toarray()
        elif embedding_type == 'features':
            # For features, we need to extract features from query text
            query_features = self._extract_query_features(query_text)
            query_embedding = self.scaler.transform([query_features])
        else:  # combined
            # Use sentence embedding for combined
            query_embedding = self.sentence_model.encode([query_text])
        
        # Calculate similarities
        similarities = cosine_similarity(query_embedding, self.embeddings[embedding_type])[0]
        
        # Get top results
        top_indices = np.argsort(similarities)[::-1][:n_results]
        
        results = []
        for idx in top_indices:
            if idx < len(self.medication_database['medications']):
                med = self.medication_database['medications'][idx].copy()
                med['similarity_score'] = float(similarities[idx])
                med['cluster'] = self.cluster_labels.get(med['name'], 'Unknown')
                results.append(med)
        
        return results
    
    def _extract_query_features(self, query_text: str) -> List[float]:
        """Extract features from query text for feature-based similarity."""
        # Simple feature extraction from query text
        text_lower = query_text.lower()
        
        # Count emotional keywords
        depression_keywords = ['sad', 'depressed', 'hopeless', 'worthless', 'empty', 'numb']
        anxiety_keywords = ['anxious', 'worried', 'nervous', 'panic', 'fear', 'scared']
        anger_keywords = ['angry', 'mad', 'furious', 'irritated', 'frustrated']
        
        depression_score = sum(1 for word in depression_keywords if word in text_lower)
        anxiety_score = sum(1 for word in anxiety_keywords if word in text_lower)
        anger_score = sum(1 for word in anger_keywords if word in text_lower)
        
        # Calculate intensity
        total_emotional_words = depression_score + anxiety_score + anger_score
        if total_emotional_words == 0:
            intensity = 1  # mild
        elif total_emotional_words <= 2:
            intensity = 1  # mild
        elif total_emotional_words <= 4:
            intensity = 2  # moderate
        elif total_emotional_words <= 6:
            intensity = 3  # severe
        else:
            intensity = 4  # crisis
        
        # Create feature vector (simplified version)
        features = [
            intensity,  # effectiveness
            len(query_text.split()),  # text length
            depression_score,
            anxiety_score,
            anger_score,
            total_emotional_words,
            len(query_text),  # text length
            0,  # pregnancy_safe (unknown)
            0,  # addiction_potential (unknown)
            0,  # withdrawal_risk (unknown)
            0,  # interaction_risk (unknown)
            0,  # monitoring_required (unknown)
            0,  # therapeutic_window (unknown)
            0,  # onset_speed (unknown)
            0,  # half_life (unknown)
            0   # bioavailability (unknown)
        ]
        
        return features
    
    def get_embedding_info(self) -> Dict:
        """Get information about the embedding system."""
        return {
            'embedding_types': list(self.embeddings.keys()),
            'embedding_shapes': {k: v.shape for k, v in self.embeddings.items()},
            'total_medications': len(self.medication_database['medications']),
            'total_lifestyle': len(self.medication_database['lifestyle_interventions']),
            'clusters': len(set(self.medication_clusters)),
            'cluster_labels': self.cluster_labels
        }
