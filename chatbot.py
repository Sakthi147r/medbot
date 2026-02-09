"""
chatbot.py
----------
Medical diagnosis chatbot using NLP (spaCy)
Analyzes symptoms and provides basic medical suggestions
"""

import spacy
from typing import Dict, List, Tuple, Optional
import numpy as np


class MedicalChatbot:
    """
    Medical chatbot for symptom analysis and diagnosis prediction
    """
    
    def __init__(self):
        """
        Initialize the medical chatbot with spaCy model and medical knowledge base
        """
        print("🔄 Loading spaCy model...")
        try:
            # Load spaCy medium English model for better semantic understanding
            self.nlp = spacy.load("en_core_web_md")
            print("✅ spaCy model loaded successfully")
        except OSError:
            print("❌ spaCy model not found. Please run:")
            print("   python -m spacy download en_core_web_md")
            raise
        
        # Medical knowledge base with symptoms, follow-ups, and prescriptions
        self.medical_knowledge = self._build_knowledge_base()
        
    def _build_knowledge_base(self) -> Dict:
        """
        Build comprehensive medical knowledge base
        
        Returns:
            dict: Medical knowledge base with conditions and their details
        """
        knowledge_base = {
            "headache": {
                "keywords": [
                    "headache", "head pain", "migraine", "head ache", 
                    "head hurts", "throbbing head", "pounding head",
                    "tension headache", "head pressure"
                ],
                "follow_up_questions": [
                    "How long have you had the headache? (hours/days)",
                    "Is the pain throbbing, sharp, or dull?",
                    "Do you have any visual disturbances or sensitivity to light?",
                    "Have you experienced nausea or vomiting?"
                ],
                "severity_keywords": {
                    "mild": ["slight", "mild", "little", "minor"],
                    "moderate": ["moderate", "noticeable", "uncomfortable"],
                    "severe": ["severe", "intense", "unbearable", "terrible", "worst"]
                },
                "prescription_logic": {
                    "mild": "💊 **Prescription:**\n- Rest in a quiet, dark room\n- Take over-the-counter pain reliever (e.g., ibuprofen 400mg)\n- Stay hydrated\n- Avoid screens for 2-3 hours\n\n⚠️ If headache persists for more than 24 hours, consult a doctor.",
                    "moderate": "💊 **Prescription:**\n- Rest in a dark, quiet room\n- Take ibuprofen 600mg or acetaminophen 1000mg\n- Apply cold compress to forehead\n- Drink plenty of water\n- Avoid caffeine and alcohol\n\n⚠️ Consult a doctor if symptoms worsen or persist beyond 48 hours.",
                    "severe": "🚨 **URGENT:**\n- This could indicate a serious condition\n- Seek immediate medical attention\n- Do not drive yourself\n- Go to the nearest emergency room\n\n⚠️ Severe headaches with sudden onset require immediate evaluation."
                }
            },
            
            "fever": {
                "keywords": [
                    "fever", "high temperature", "hot", "burning up", 
                    "temperature", "feverish", "chills", "sweating",
                    "body heat", "pyrexia"
                ],
                "follow_up_questions": [
                    "What is your current temperature? (in °F or °C)",
                    "How long have you had the fever?",
                    "Are you experiencing chills or sweating?",
                    "Do you have any other symptoms (cough, sore throat, body aches)?"
                ],
                "severity_keywords": {
                    "mild": ["low", "slight", "mild", "minor", "99", "100"],
                    "moderate": ["moderate", "101", "102"],
                    "severe": ["high", "severe", "103", "104", "105"]
                },
                "prescription_logic": {
                    "mild": "💊 **Prescription:**\n- Take acetaminophen (500-1000mg) or ibuprofen (400mg)\n- Drink plenty of fluids (water, electrolyte drinks)\n- Rest and stay cool\n- Monitor temperature every 4 hours\n\n⚠️ If fever lasts more than 3 days, see a doctor.",
                    "moderate": "💊 **Prescription:**\n- Take acetaminophen 1000mg every 6 hours\n- Drink 8-10 glasses of water daily\n- Use lukewarm sponge baths\n- Rest completely\n- Monitor temperature closely\n\n⚠️ Consult a doctor if fever exceeds 102°F for more than 2 days.",
                    "severe": "🚨 **URGENT:**\n- Temperature above 103°F requires medical attention\n- Seek immediate medical care\n- Continue hydration\n- Do not use aspirin for children\n\n⚠️ Go to emergency room if accompanied by confusion, difficulty breathing, or severe headache."
                }
            },
            
            "cold": {
                "keywords": [
                    "cold", "runny nose", "sneezing", "congestion", 
                    "stuffy nose", "sore throat", "cough", "common cold",
                    "nasal congestion", "mucus", "sniffles"
                ],
                "follow_up_questions": [
                    "How long have you had these symptoms?",
                    "Do you have a sore throat or cough?",
                    "Are you experiencing nasal congestion?",
                    "Do you have body aches or fatigue?"
                ],
                "severity_keywords": {
                    "mild": ["slight", "mild", "little", "minor", "starting"],
                    "moderate": ["moderate", "uncomfortable", "annoying"],
                    "severe": ["severe", "terrible", "can't breathe", "chest pain"]
                },
                "prescription_logic": {
                    "mild": "💊 **Prescription:**\n- Rest and get adequate sleep (7-8 hours)\n- Drink warm fluids (tea, soup, warm water)\n- Use saline nasal spray\n- Take vitamin C supplements\n- Gargle with warm salt water\n\n⚠️ Recovery typically takes 7-10 days.",
                    "moderate": "💊 **Prescription:**\n- Rest completely for 2-3 days\n- Take decongestant (pseudoephedrine 30mg) if needed\n- Use steam inhalation 2-3 times daily\n- Drink warm liquids frequently\n- Take throat lozenges for sore throat\n- Consider over-the-counter cold medicine\n\n⚠️ See a doctor if symptoms worsen after 5 days.",
                    "severe": "🚨 **ATTENTION NEEDED:**\n- Severe cold symptoms may indicate flu or infection\n- Consult a doctor within 24 hours\n- Continue hydration and rest\n- Monitor for fever above 101°F\n\n⚠️ Seek immediate care if experiencing difficulty breathing or chest pain."
                }
            },
            
            "stomach_pain": {
                "keywords": [
                    "stomach pain", "stomach ache", "abdominal pain", 
                    "belly pain", "tummy ache", "cramping", "stomach cramps",
                    "digestive pain", "gastric pain", "stomach upset"
                ],
                "follow_up_questions": [
                    "Where exactly is the pain located? (upper, lower, left, right)",
                    "Is the pain sharp, dull, or cramping?",
                    "Have you experienced nausea, vomiting, or diarrhea?",
                    "When did you last eat? What did you eat?"
                ],
                "severity_keywords": {
                    "mild": ["mild", "slight", "minor", "discomfort"],
                    "moderate": ["moderate", "uncomfortable", "cramping"],
                    "severe": ["severe", "sharp", "unbearable", "intense"]
                },
                "prescription_logic": {
                    "mild": "💊 **Prescription:**\n- Avoid solid foods for 2-3 hours\n- Drink clear fluids (water, ginger tea)\n- Try the BRAT diet (Bananas, Rice, Applesauce, Toast)\n- Avoid spicy, fatty, or acidic foods\n- Rest in a comfortable position\n\n⚠️ If pain persists for more than 24 hours, consult a doctor.",
                    "moderate": "💊 **Prescription:**\n- Fast for 4-6 hours (liquids only)\n- Take antacid if experiencing heartburn\n- Apply heat pad to abdomen\n- Drink chamomile or peppermint tea\n- Eat bland foods when ready\n- Avoid NSAIDs (ibuprofen) as they can irritate stomach\n\n⚠️ See a doctor if pain worsens or you develop fever.",
                    "severe": "🚨 **URGENT:**\n- Severe abdominal pain requires immediate evaluation\n- Do not eat or drink anything\n- Seek emergency medical care immediately\n- Could indicate appendicitis, obstruction, or other serious condition\n\n⚠️ Go to emergency room, especially if accompanied by fever, vomiting, or rigid abdomen."
                }
            },
            
            "cough": {
                "keywords": [
                    "cough", "coughing", "persistent cough", "dry cough",
                    "wet cough", "hacking cough", "tickle in throat",
                    "chest congestion", "phlegm"
                ],
                "follow_up_questions": [
                    "Is it a dry cough or are you coughing up mucus?",
                    "How long have you had the cough?",
                    "Do you have any chest pain or tightness?",
                    "Are you experiencing shortness of breath?"
                ],
                "severity_keywords": {
                    "mild": ["mild", "occasional", "slight", "tickle"],
                    "moderate": ["frequent", "persistent", "annoying"],
                    "severe": ["severe", "constant", "painful", "blood", "can't sleep"]
                },
                "prescription_logic": {
                    "mild": "💊 **Prescription:**\n- Drink warm fluids (honey-lemon tea, warm water)\n- Use throat lozenges or cough drops\n- Breathe in steam from a bowl of hot water\n- Stay hydrated throughout the day\n- Avoid irritants (smoke, strong perfumes)\n\n⚠️ If cough persists for more than 2 weeks, see a doctor.",
                    "moderate": "💊 **Prescription:**\n- Take cough suppressant (dextromethorphan) for dry cough\n- Use expectorant (guaifenesin) for wet cough\n- Drink plenty of warm fluids\n- Use humidifier at night\n- Honey (1-2 tablespoons) before bed\n- Elevate head while sleeping\n\n⚠️ Consult a doctor if cough lasts more than 3 weeks or worsens.",
                    "severe": "🚨 **URGENT:**\n- Severe or bloody cough requires immediate attention\n- Seek medical care within 24 hours\n- If coughing up blood, go to emergency room\n- Monitor for difficulty breathing\n\n⚠️ Could indicate pneumonia, bronchitis, or other serious condition."
                }
            },
            
            "diarrhea": {
                "keywords": [
                    "diarrhea", "loose stools", "watery stool", "frequent bowel",
                    "upset stomach", "digestive issues", "running stomach"
                ],
                "follow_up_questions": [
                    "How many bowel movements have you had today?",
                    "Is there any blood in the stool?",
                    "Are you experiencing cramping or fever?",
                    "Have you eaten anything unusual recently?"
                ],
                "severity_keywords": {
                    "mild": ["mild", "occasional", "few times"],
                    "moderate": ["frequent", "several times", "moderate"],
                    "severe": ["severe", "constant", "blood", "dehydrated"]
                },
                "prescription_logic": {
                    "mild": "💊 **Prescription:**\n- Stay hydrated with water and electrolyte drinks\n- Follow BRAT diet (Bananas, Rice, Applesauce, Toast)\n- Avoid dairy, caffeine, and fatty foods\n- Rest and let digestive system recover\n\n⚠️ If symptoms persist beyond 48 hours, see a doctor.",
                    "moderate": "💊 **Prescription:**\n- Drink oral rehydration solution (ORS)\n- Take loperamide (Imodium) if no fever\n- Eat small, frequent bland meals\n- Avoid fruits, vegetables, and dairy temporarily\n- Monitor for dehydration signs\n\n⚠️ Consult a doctor if diarrhea lasts more than 3 days.",
                    "severe": "🚨 **URGENT:**\n- Severe diarrhea can cause dangerous dehydration\n- Seek medical attention immediately if:\n  * Blood in stool\n  * High fever (>102°F)\n  * Severe dehydration\n  * Dizziness or confusion\n\n⚠️ Go to emergency room if experiencing severe symptoms."
                }
            }
        }
        
        return knowledge_base
    
    def predict_diagnosis(self, user_input: str) -> Tuple[Optional[str], float]:
        """
        Predict diagnosis based on user symptoms using NLP
        
        Args:
            user_input (str): User's symptom description
            
        Returns:
            tuple: (diagnosis, confidence_score) or (None, 0.0) if no match
        """
        if not user_input or len(user_input.strip()) < 3:
            return None, 0.0
        
        # Process user input with spaCy
        doc = self.nlp(user_input.lower())
        
        # Calculate similarity scores for each condition
        best_match = None
        best_score = 0.0
        
        for condition, data in self.medical_knowledge.items():
            # Check keyword matching first (rule-based)
            keyword_match = False
            for keyword in data["keywords"]:
                if keyword in user_input.lower():
                    keyword_match = True
                    break
            
            # If keyword match found, boost score
            if keyword_match:
                # Use semantic similarity for better matching
                condition_doc = self.nlp(condition)
                similarity = doc.similarity(condition_doc)
                
                # Boost score due to keyword match
                final_score = similarity * 1.5 if similarity > 0 else 0.7
                
                # Check for multiple keyword matches (higher confidence)
                match_count = sum(1 for kw in data["keywords"] if kw in user_input.lower())
                if match_count > 1:
                    final_score += 0.1 * match_count
                
                if final_score > best_score:
                    best_score = final_score
                    best_match = condition
        
        # If no keyword match, try semantic similarity
        if not best_match:
            for condition, data in self.medical_knowledge.items():
                # Create a combined text of all keywords
                keywords_text = " ".join(data["keywords"])
                keywords_doc = self.nlp(keywords_text)
                
                similarity = doc.similarity(keywords_doc)
                
                if similarity > best_score and similarity > 0.3:  # Threshold
                    best_score = similarity
                    best_match = condition
        
        return best_match, min(best_score, 1.0)
    
    def get_follow_up_questions(self, diagnosis: str) -> List[str]:
        """
        Get follow-up questions for a specific diagnosis
        
        Args:
            diagnosis (str): The predicted diagnosis
            
        Returns:
            list: List of follow-up questions
        """
        if diagnosis in self.medical_knowledge:
            return self.medical_knowledge[diagnosis]["follow_up_questions"]
        return []
    
    def generate_prescription(self, diagnosis: str, severity: str = "moderate", 
                            follow_up_answers: Optional[Dict] = None) -> str:
        """
        Generate prescription based on diagnosis and severity
        
        Args:
            diagnosis (str): The predicted diagnosis
            severity (str): Severity level (mild, moderate, severe)
            follow_up_answers (dict): Answers to follow-up questions
            
        Returns:
            str: Formatted prescription text
        """
        if diagnosis not in self.medical_knowledge:
            return "⚠️ Unable to generate prescription. Please consult a healthcare professional."
        
        # Get prescription logic
        prescription_logic = self.medical_knowledge[diagnosis]["prescription_logic"]
        
        # Determine severity if not provided
        if follow_up_answers:
            detected_severity = self._detect_severity(diagnosis, follow_up_answers)
            severity = detected_severity if detected_severity else severity
        
        # Get prescription for severity level
        prescription = prescription_logic.get(severity, prescription_logic["moderate"])
        
        # Add general disclaimer
        disclaimer = "\n\n" + "="*60 + "\n"
        disclaimer += "⚕️ **MEDICAL DISCLAIMER**\n"
        disclaimer += "This is a preliminary assessment only. "
        disclaimer += "Please consult a licensed healthcare provider for proper diagnosis and treatment.\n"
        disclaimer += "In case of emergency, call 911 or visit the nearest emergency room.\n"
        disclaimer += "="*60
        
        return prescription + disclaimer
    
    def _detect_severity(self, diagnosis: str, follow_up_answers: Dict) -> Optional[str]:
        """
        Detect severity based on follow-up answers
        
        Args:
            diagnosis (str): The diagnosis
            follow_up_answers (dict): Dictionary of answers
            
        Returns:
            str: Detected severity level or None
        """
        if diagnosis not in self.medical_knowledge:
            return None
        
        severity_keywords = self.medical_knowledge[diagnosis].get("severity_keywords", {})
        
        # Convert all answers to lowercase string
        all_answers = " ".join(str(v).lower() for v in follow_up_answers.values())
        
        # Check for severe indicators first
        for keyword in severity_keywords.get("severe", []):
            if keyword in all_answers:
                return "severe"
        
        # Check for moderate indicators
        for keyword in severity_keywords.get("moderate", []):
            if keyword in all_answers:
                return "moderate"
        
        # Check for mild indicators
        for keyword in severity_keywords.get("mild", []):
            if keyword in all_answers:
                return "mild"
        
        return None
    
    def get_condition_names(self) -> List[str]:
        """
        Get list of all conditions in knowledge base
        
        Returns:
            list: List of condition names
        """
        return list(self.medical_knowledge.keys())


# Test the chatbot when run directly
if __name__ == "__main__":
    print("Testing Medical Chatbot...")
    print("-" * 50)
    
    # Initialize chatbot
    chatbot = MedicalChatbot()
    
    # Test cases
    test_symptoms = [
        "I have a severe headache and nausea",
        "I'm running a high fever with chills",
        "My stomach hurts really bad",
        "I have a runny nose and sore throat"
    ]
    
    for symptom in test_symptoms:
        print(f"\n🔍 Testing: '{symptom}'")
        diagnosis, confidence = chatbot.predict_diagnosis(symptom)
        if diagnosis:
            print(f"✅ Diagnosis: {diagnosis.upper()}")
            print(f"📊 Confidence: {confidence:.2%}")
            questions = chatbot.get_follow_up_questions(diagnosis)
            print(f"❓ Follow-up questions: {len(questions)}")
        else:
            print("❌ No diagnosis found")
    
    print("\n" + "="*50)
    print("✅ Chatbot test complete!")
