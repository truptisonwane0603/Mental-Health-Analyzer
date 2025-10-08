from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import random
from simple_ml_recommender import SimpleMLRecommender

app = Flask(__name__)
CORS(app)

# Simple in-memory "database"
USERS = []
HISTORY = {}

# Initialize ML medication recommender
ml_recommender = SimpleMLRecommender()

def analyze_sentiment(message):
    """
    Clinical mental health sentiment analysis.
    Returns: specific mental health state and intensity level.
    """
    message_lower = message.lower()
    
    # Complex/Secondary Emotions
    shame_guilt_words = [
        'shame', 'ashamed', 'guilt', 'guilty', 'regret', 'remorse', 'sorry',
        'embarrassed', 'humiliated', 'mortified', 'disgrace', 'disgraced'
    ]
    
    pride_words = [
        'proud', 'accomplished', 'achieved', 'success', 'successful', 'victory',
        'triumph', 'conquered', 'mastered', 'excellence', 'outstanding'
    ]
    
    envy_jealousy_words = [
        'envy', 'envious', 'jealous', 'jealousy', 'resent', 'resentment',
        'bitter', 'bitterness', 'covet', 'coveting', 'green-eyed'
    ]
    
    love_affection_words = [
        'love', 'loved', 'adore', 'adored', 'cherish', 'treasure', 'beloved',
        'affection', 'affectionate', 'caring', 'tender', 'warm', 'fond',
        'devoted', 'passionate', 'romantic', 'intimate', 'close'
    ]
    
    loneliness_words = [
        'lonely', 'loneliness', 'isolated', 'alone', 'abandoned', 'rejected',
        'excluded', 'left out', 'disconnected', 'separated', 'distant'
    ]
    
    hope_optimism_words = [
        'hope', 'hopeful', 'optimistic', 'optimism', 'confident', 'faith',
        'belief', 'trust', 'expectation', 'anticipation', 'excitement',
        'enthusiasm', 'eager', 'looking forward'
    ]
    
    despair_words = [
        'despair', 'hopeless', 'hopelessness', 'desperate', 'desperation',
        'helpless', 'powerless', 'defeated', 'crushed', 'broken', 'destroyed'
    ]
    
    gratitude_words = [
        'grateful', 'gratitude', 'thankful', 'thanks', 'appreciate',
        'appreciation', 'blessed', 'fortunate', 'lucky', 'privileged'
    ]
    
    # Clinical/Mental Health Relevant Emotions
    depression_words = [
        'depressed', 'depression', 'melancholy', 'sad', 'sorrow', 'grief',
        'mourning', 'blue', 'down', 'low', 'empty', 'void', 'numb',
        'flat', 'dull', 'lifeless', 'hopeless', 'worthless', 'useless'
    ]
    
    anxiety_words = [
        'anxious', 'anxiety', 'worried', 'worry', 'nervous', 'uneasy',
        'restless', 'agitated', 'tense', 'stressed', 'overwhelmed',
        'panic', 'panicked', 'terrified', 'fear', 'fearful', 'scared'
    ]
    
    irritability_words = [
        'irritable', 'irritated', 'annoyed', 'frustrated', 'angry', 'mad',
        'furious', 'rage', 'raging', 'livid', 'fuming', 'seething'
    ]
    
    numbness_words = [
        'numb', 'numbness', 'empty', 'void', 'hollow', 'flat', 'dull',
        'lifeless', 'emotionless', 'detached', 'disconnected', 'unfeeling'
    ]
    
    overwhelm_words = [
        'overwhelmed', 'overwhelming', 'stressed', 'stress', 'pressure',
        'burden', 'burdened', 'swamped', 'drowning', 'sinking', 'crushed'
    ]
    
    confusion_words = [
        'confused', 'confusion', 'lost', 'disoriented', 'bewildered',
        'perplexed', 'puzzled', 'unclear', 'uncertain', 'unsure'
    ]
    
    euphoria_words = [
        'euphoric', 'euphoria', 'manic', 'mania', 'high', 'elated',
        'ecstatic', 'thrilled', 'exhilarated', 'excited', 'energized'
    ]
    
    self_hatred_words = [
        'hate myself', 'self-hate', 'self-loathing', 'worthless', 'useless',
        'stupid', 'dumb', 'idiot', 'failure', 'loser', 'pathetic',
        'disgusting', 'revolting', 'unworthy', 'unlovable'
    ]
    
    # Basic positive words
    positive_words = [
        'happy', 'joy', 'excited', 'great', 'wonderful', 'amazing', 'fantastic',
        'good', 'better', 'best', 'excellent', 'perfect', 'awesome', 'brilliant',
        'outstanding', 'fabulous', 'marvelous', 'delighted', 'pleased', 'satisfied',
        'content', 'peaceful', 'calm', 'fun', 'laugh', 'smile', 'cheerful',
        'bright', 'sunny', 'beautiful', 'gorgeous', 'stunning', 'magnificent'
    ]
    
    # Basic negative words
    negative_words = [
        'sad', 'tired', 'exhausted', 'hurt', 'pain', 'suffering', 'struggling',
        'difficult', 'hard', 'tough', 'terrible', 'awful', 'horrible', 'hate',
        'loathe', 'despise', 'rejected', 'betrayed', 'broken', 'devastated',
        'crushed', 'defeated', 'failed', 'mistake', 'embarrassed', 'humiliated'
    ]
    
    # Moderate/neutral indicators
    moderate_words = [
        'okay', 'fine', 'alright', 'normal', 'average', 'regular', 'typical',
        'standard', 'usual', 'common', 'ordinary', 'routine', 'boring',
        'neutral', 'indifferent', 'unclear', 'unsure', 'maybe', 'perhaps',
        'possibly', 'might', 'could', 'sometimes', 'occasionally', 'mixed'
    ]
    
    # Count all emotion categories
    positive_count = sum(1 for word in positive_words if word in message_lower)
    negative_count = sum(1 for word in negative_words if word in message_lower)
    moderate_count = sum(1 for word in moderate_words if word in message_lower)
    
    # Count complex emotions
    shame_guilt_count = sum(1 for word in shame_guilt_words if word in message_lower)
    pride_count = sum(1 for word in pride_words if word in message_lower)
    envy_jealousy_count = sum(1 for word in envy_jealousy_words if word in message_lower)
    love_affection_count = sum(1 for word in love_affection_words if word in message_lower)
    loneliness_count = sum(1 for word in loneliness_words if word in message_lower)
    hope_optimism_count = sum(1 for word in hope_optimism_words if word in message_lower)
    despair_count = sum(1 for word in despair_words if word in message_lower)
    gratitude_count = sum(1 for word in gratitude_words if word in message_lower)
    
    # Count clinical/mental health emotions
    depression_count = sum(1 for word in depression_words if word in message_lower)
    anxiety_count = sum(1 for word in anxiety_words if word in message_lower)
    irritability_count = sum(1 for word in irritability_words if word in message_lower)
    numbness_count = sum(1 for word in numbness_words if word in message_lower)
    overwhelm_count = sum(1 for word in overwhelm_words if word in message_lower)
    confusion_count = sum(1 for word in confusion_words if word in message_lower)
    euphoria_count = sum(1 for word in euphoria_words if word in message_lower)
    self_hatred_count = sum(1 for word in self_hatred_words if word in message_lower)
    
    # Check for emotional intensity indicators
    intensity_words = ['very', 'extremely', 'incredibly', 'totally', 'completely', 'absolutely']
    intensity_count = sum(1 for word in intensity_words if word in message_lower)
    
    # Check for exclamation marks and caps (emotional intensity)
    exclamation_count = message.count('!')
    caps_ratio = sum(1 for c in message if c.isupper()) / max(len(message), 1)
    
    # Calculate intensity level
    total_emotional_indicators = (positive_count + negative_count + depression_count + 
                                anxiety_count + irritability_count + numbness_count + 
                                overwhelm_count + confusion_count + euphoria_count + 
                                self_hatred_count + shame_guilt_count + loneliness_count + 
                                despair_count)
    
    # Determine intensity level
    if total_emotional_indicators == 0:
        intensity = "Mild"
    elif total_emotional_indicators <= 2:
        intensity = "Mild"
    elif total_emotional_indicators <= 4:
        intensity = "Moderate"
    elif total_emotional_indicators <= 6:
        intensity = "Severe"
    else:
        intensity = "Crisis"
    
    # Add intensity modifiers
    if intensity_count >= 2:
        if intensity == "Mild":
            intensity = "Moderate"
        elif intensity == "Moderate":
            intensity = "Severe"
        elif intensity == "Severe":
            intensity = "Crisis"
    
    # Check for crisis indicators
    crisis_indicators = ['suicide', 'kill myself', 'end it all', 'not worth living', 
                        'better off dead', 'want to die', 'harm myself', 'hurt myself']
    has_crisis_indicators = any(indicator in message_lower for indicator in crisis_indicators)
    
    if has_crisis_indicators:
        intensity = "Crisis"
    
    # Determine primary mental health state
    mental_health_states = {
        'Depression': depression_count + despair_count + self_hatred_count + shame_guilt_count,
        'Anxiety': anxiety_count + overwhelm_count,
        'Panic': anxiety_count + (1 if 'panic' in message_lower or 'terrified' in message_lower else 0),
        'Irritability': irritability_count + envy_jealousy_count,
        'Numbness': numbness_count + (1 if 'empty' in message_lower or 'void' in message_lower else 0),
        'Overwhelm': overwhelm_count + (1 if 'drowning' in message_lower or 'sinking' in message_lower else 0),
        'Confusion': confusion_count,
        'Euphoria': euphoria_count + (1 if 'manic' in message_lower else 0),
        'Loneliness': loneliness_count,
        'Gratitude': gratitude_count + love_affection_count,
        'Hope': hope_optimism_count + pride_count
    }
    
    # Find the dominant mental health state
    dominant_state = max(mental_health_states, key=mental_health_states.get)
    dominant_score = mental_health_states[dominant_state]
    
    # If no clear dominant state, check for basic emotions
    if dominant_score == 0:
        if positive_count > negative_count:
            dominant_state = "Well-being"
        elif negative_count > positive_count:
            dominant_state = "Distress"
        else:
            dominant_state = "Neutral"
    
    # Calculate confidence based on dominance and intensity
    confidence = min(95.0, 60.0 + (dominant_score * 5) + (intensity_count * 3))
    
    return dominant_state, intensity, confidence

@app.route("/")
def home():
    return jsonify({"message":"Mental Health Analyzer Backend is running!"})

@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    if not (username and email and password):
        return jsonify({"message":"Missing fields"}), 400
    if any(u['email']==email for u in USERS):
        return jsonify({"message":"Email already exists"}), 409
    user = {"username":username, "email":email, "password":password}
    USERS.append(user)
    HISTORY[email] = []
    return jsonify({"message":f"Account created for {username}"}), 201

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    for u in USERS:
        if u['email']==email and u['password']==password:
            return jsonify({"message":"Login successful","email":email, "username":u['username']}), 200
    return jsonify({"message":"Invalid credentials"}), 401

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Accepts JSON: { email, message }
    Returns intelligent sentiment analysis result, stores in HISTORY.
    """
    data = request.get_json() or {}
    email = data.get("email")
    message = data.get("message", "")
    if not email:
        return jsonify({"message":"Missing email"}), 400
    
    # Use clinical mental health analysis
    mental_state, intensity, confidence = analyze_sentiment(message)
    
    result = {
        "message": message, 
        "mental_state": mental_state,
        "intensity": intensity,
        "confidence": round(confidence, 1)
    }
    
    # Add timestamp for better history tracking
    import datetime
    result["timestamp"] = datetime.datetime.now().isoformat()
    
    # save to history
    if email in HISTORY:
        HISTORY[email].append(result)
    else:
        HISTORY[email] = [result]
    
    return jsonify(result), 200

@app.route("/history", methods=["GET"])
def get_history():
    email = request.args.get("email")
    if not email:
        return jsonify({"message":"Missing email param"}), 400
    return jsonify({"history": HISTORY.get(email, [])}), 200

@app.route("/test-sentiment", methods=["POST"])
def test_sentiment():
    """
    Test endpoint to debug sentiment analysis
    """
    data = request.get_json() or {}
    message = data.get("message", "")
    
    sentiment, confidence = analyze_sentiment(message)
    
    return jsonify({
        "message": message,
        "sentiment": sentiment,
        "confidence": confidence,
        "debug": "Sentiment analysis test"
    }), 200

def get_medication_recommendations(mental_state, intensity, user_history=None, user_text=""):
    """
    Generate medication recommendations using ML-based analysis.
    This is a simplified educational system - NOT medical advice.
    """
    try:
        # Use ML recommender for personalized recommendations
        recommendations = ml_recommender.get_recommendations(user_text, user_history)
        return recommendations
    except Exception as e:
        print(f"Error in ML recommender: {e}")
        # Fallback to basic recommendations
        return {
            'medications': [
                {
                    'name': 'Consult a Mental Health Professional',
                    'type': 'Professional',
                    'description': 'Professional evaluation recommended for your specific condition',
                    'dosage': 'As prescribed',
                    'side_effects': 'None - professional monitoring',
                    'effectiveness': 'High',
                    'time_to_effect': 'Varies',
                    'similarity_score': 0.0,
                    'recommendation_reason': 'Fallback recommendation due to system error'
                }
            ],
            'lifestyle': [
                {
                    'name': 'Regular Exercise',
                    'type': 'Lifestyle',
                    'description': '30 minutes of moderate exercise daily can improve mood and reduce anxiety',
                    'dosage': '30 minutes daily',
                    'side_effects': 'None',
                    'effectiveness': 'High',
                    'time_to_effect': '2-4 weeks',
                    'similarity_score': 0.0,
                    'recommendation_reason': 'Evidence-based lifestyle intervention'
                }
            ],
            'disclaimer': 'This information is for educational purposes only and should not replace professional medical advice. Always consult with a qualified healthcare provider before starting any medication.'
        }

@app.route("/medications", methods=["POST"])
def get_medications():
    """
    Get medication recommendations based on mental health analysis and user history using ML.
    """
    data = request.get_json() or {}
    email = data.get("email")
    mental_state = data.get("mental_state")
    intensity = data.get("intensity")
    user_text = data.get("user_text", "")
    
    if not email or not mental_state:
        return jsonify({"message": "Missing required fields"}), 400
    
    # Get user history for context
    user_history = HISTORY.get(email, [])
    
    # Generate ML-based recommendations
    recommendations = get_medication_recommendations(mental_state, intensity, user_history, user_text)
    
    return jsonify(recommendations), 200

@app.route("/embedding-info", methods=["GET"])
def get_embedding_info():
    """
    Get information about the ML embedding system.
    """
    try:
        info = ml_recommender.get_embedding_info()
        return jsonify(info), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

