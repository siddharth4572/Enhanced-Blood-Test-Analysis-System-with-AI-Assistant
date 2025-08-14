import random
import re
from datetime import datetime

class MedicalChatbot:
    def __init__(self):
        self.name = "Dr. AI Assistant"
        self.conversation_history = []
        
        # Define medical knowledge base for blood tests
        self.knowledge_base = {
            'hemoglobin': {
                'normal_range': {'male': '13.5-17.5 g/dL', 'female': '12.0-16.0 g/dL'},
                'low_causes': ['Iron deficiency anemia', 'Chronic diseases', 'Blood loss', 'Nutritional deficiencies'],
                'high_causes': ['Polycythemia', 'Dehydration', 'Lung disease', 'Heart disease'],
                'symptoms_low': ['Fatigue', 'Weakness', 'Shortness of breath', 'Cold hands and feet'],
                'symptoms_high': ['Headaches', 'Dizziness', 'High blood pressure', 'Blurred vision']
            },
            'platelets': {
                'normal_range': '150,000-450,000 cells/μL',
                'low_causes': ['Autoimmune disorders', 'Certain medications', 'Infections', 'Liver disease'],
                'high_causes': ['Inflammatory disorders', 'Iron deficiency', 'Cancer', 'After surgery'],
                'symptoms_low': ['Easy bruising', 'Prolonged bleeding', 'Frequent nosebleeds'],
                'symptoms_high': ['Blood clots', 'Chest pain', 'Weakness', 'Headaches']
            },
            'wbc': {
                'normal_range': '4,000-11,000 cells/μL',
                'low_causes': ['Viral infections', 'Autoimmune disorders', 'Certain medications', 'Bone marrow disorders'],
                'high_causes': ['Bacterial infections', 'Inflammatory conditions', 'Stress', 'Smoking'],
                'symptoms_low': ['Frequent infections', 'Fever', 'Fatigue'],
                'symptoms_high': ['Fever', 'Fatigue', 'Weight loss', 'Night sweats']
            },
            'rbc': {
                'normal_range': {'male': '4.5-6.0 million cells/μL', 'female': '4.0-5.5 million cells/μL'},
                'low_causes': ['Anemia', 'Blood loss', 'Bone marrow problems', 'Nutritional deficiencies'],
                'high_causes': ['Polycythemia', 'Dehydration', 'Heart disease', 'Kidney disease'],
                'symptoms_low': ['Fatigue', 'Weakness', 'Pale skin', 'Shortness of breath'],
                'symptoms_high': ['Headaches', 'Dizziness', 'High blood pressure', 'Blurred vision']
            }
        }
        
        # Define response patterns
        self.greeting_patterns = [
            r'hello|hi|hey|good morning|good afternoon|good evening',
            r'how are you',
            r'what\'s up'
        ]
        
        self.greeting_responses = [
            "Hello! I'm Dr. AI Assistant. I'm here to help you understand your blood test results. How can I assist you today?",
            "Hi there! I'm your medical AI assistant specializing in blood test interpretation. What would you like to know?",
            "Good day! I'm here to help explain blood test parameters and results. What questions do you have?",
        ]
        
        # Medical question patterns
        self.medical_patterns = {
            'hemoglobin': [
                r'hemoglobin|hb|haemoglobin',
                r'anemia|anaemia',
                r'iron deficiency'
            ],
            'platelets': [
                r'platelet|thrombocyte',
                r'bleeding|bruising',
                r'clotting'
            ],
            'wbc': [
                r'white blood cell|wbc|leukocyte',
                r'infection|immune',
                r'leukocytosis|leukopenia'
            ],
            'rbc': [
                r'red blood cell|rbc|erythrocyte',
                r'oxygen|carrying capacity'
            ],
            'general': [
                r'blood test|lab result|pathology',
                r'normal range|reference range',
                r'high|low|abnormal'
            ]
        }
    
    def add_to_history(self, user_input, response):
        """Add conversation to history"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.conversation_history.append({
            'timestamp': timestamp,
            'user': user_input,
            'bot': response
        })
    
    def detect_intent(self, user_input):
        """Detect the intent of user input"""
        user_input_lower = user_input.lower()
        
        # Check for greetings
        for pattern in self.greeting_patterns:
            if re.search(pattern, user_input_lower):
                return 'greeting'
        
        # Check for medical topics
        for topic, patterns in self.medical_patterns.items():
            for pattern in patterns:
                if re.search(pattern, user_input_lower):
                    return topic
        
        return 'general'
    
    def generate_response(self, user_input):
        """Generate appropriate response based on user input"""
        intent = self.detect_intent(user_input)
        
        if intent == 'greeting':
            response = random.choice(self.greeting_responses)
        
        elif intent == 'hemoglobin':
            response = self.get_hemoglobin_info(user_input)
        
        elif intent == 'platelets':
            response = self.get_platelet_info(user_input)
        
        elif intent == 'wbc':
            response = self.get_wbc_info(user_input)
        
        elif intent == 'rbc':
            response = self.get_rbc_info(user_input)
        
        elif intent == 'general':
            response = self.get_general_medical_info(user_input)
        
        else:
            response = self.get_default_response()
        
        # Add to conversation history
        self.add_to_history(user_input, response)
        
        return response
    
    def get_hemoglobin_info(self, user_input):
        """Provide information about hemoglobin"""
        hb_info = self.knowledge_base['hemoglobin']
        
        if 'low' in user_input.lower() or 'anemia' in user_input.lower():
            return f"""**Low Hemoglobin (Anemia) Information:**

**Normal Range:** 
- Male: {hb_info['normal_range']['male']}
- Female: {hb_info['normal_range']['female']}

**Common Causes of Low Hemoglobin:**
- {', '.join(hb_info['low_causes'])}

**Symptoms:**
- {', '.join(hb_info['symptoms_low'])}

**Recommendation:** If your hemoglobin is low, consult with your healthcare provider for proper evaluation and treatment."""

        elif 'high' in user_input.lower():
            return f"""**High Hemoglobin Information:**

**Normal Range:** 
- Male: {hb_info['normal_range']['male']}
- Female: {hb_info['normal_range']['female']}

**Common Causes of High Hemoglobin:**
- {', '.join(hb_info['high_causes'])}

**Symptoms:**
- {', '.join(hb_info['symptoms_high'])}

**Recommendation:** High hemoglobin should be evaluated by a healthcare professional."""

        else:
            return f"""**Hemoglobin Information:**

Hemoglobin is a protein in red blood cells that carries oxygen throughout your body.

**Normal Range:** 
- Male: {hb_info['normal_range']['male']}
- Female: {hb_info['normal_range']['female']}

**Function:** Transports oxygen from lungs to tissues and returns carbon dioxide to lungs.

Would you like to know about high or low hemoglobin levels specifically?"""
    
    def get_platelet_info(self, user_input):
        """Provide information about platelets"""
        platelet_info = self.knowledge_base['platelets']
        
        return f"""**Platelet Information:**

**Normal Range:** {platelet_info['normal_range']}

**Function:** Platelets help your blood clot to stop bleeding.

**Low Platelet Count (Thrombocytopenia):**
- Causes: {', '.join(platelet_info['low_causes'])}
- Symptoms: {', '.join(platelet_info['symptoms_low'])}

**High Platelet Count (Thrombocytosis):**
- Causes: {', '.join(platelet_info['high_causes'])}
- Symptoms: {', '.join(platelet_info['symptoms_high'])}

**Recommendation:** Abnormal platelet counts should be evaluated by a healthcare provider."""
    
    def get_wbc_info(self, user_input):
        """Provide information about white blood cells"""
        wbc_info = self.knowledge_base['wbc']
        
        return f"""**White Blood Cell (WBC) Information:**

**Normal Range:** {wbc_info['normal_range']}

**Function:** White blood cells are part of your immune system and help fight infections.

**Low WBC Count (Leukopenia):**
- Causes: {', '.join(wbc_info['low_causes'])}
- Symptoms: {', '.join(wbc_info['symptoms_low'])}

**High WBC Count (Leukocytosis):**
- Causes: {', '.join(wbc_info['high_causes'])}
- Symptoms: {', '.join(wbc_info['symptoms_high'])}

**Recommendation:** Abnormal WBC counts may indicate infection or other conditions requiring medical attention."""
    
    def get_rbc_info(self, user_input):
        """Provide information about red blood cells"""
        rbc_info = self.knowledge_base['rbc']
        
        return f"""**Red Blood Cell (RBC) Information:**

**Normal Range:** 
- Male: {rbc_info['normal_range']['male']}
- Female: {rbc_info['normal_range']['female']}

**Function:** Red blood cells carry oxygen from your lungs to the rest of your body.

**Low RBC Count:**
- Causes: {', '.join(rbc_info['low_causes'])}
- Symptoms: {', '.join(rbc_info['symptoms_low'])}

**High RBC Count:**
- Causes: {', '.join(rbc_info['high_causes'])}
- Symptoms: {', '.join(rbc_info['symptoms_high'])}

**Recommendation:** Abnormal RBC counts should be evaluated by a healthcare professional."""
    
    def get_general_medical_info(self, user_input):
        """Provide general medical information"""
        responses = [
            """**General Blood Test Information:**

Blood tests are important diagnostic tools that help healthcare providers:
- Assess your overall health
- Detect diseases early
- Monitor chronic conditions
- Check how well treatments are working

**Common Blood Test Parameters:**
- **CBC (Complete Blood Count):** Measures different blood cell types
- **Hemoglobin:** Oxygen-carrying protein
- **Platelets:** Blood clotting cells
- **White Blood Cells:** Infection-fighting cells
- **Red Blood Cells:** Oxygen-carrying cells

What specific parameter would you like to know more about?""",

            """**Understanding Blood Test Results:**

**Normal vs. Abnormal:**
- Results outside normal ranges don't always mean you have a health problem
- Many factors can affect results (medications, time of day, recent activities)
- Always discuss results with your healthcare provider

**Important Notes:**
- Reference ranges may vary between labs
- Your doctor considers your overall health when interpreting results
- Trends over time are often more important than single test results

Is there a specific result you'd like me to explain?""",

            """**Blood Test Safety & Preparation:**

**Before Your Test:**
- Follow any fasting instructions
- Stay hydrated (unless told otherwise)
- Inform your doctor about medications
- Avoid strenuous exercise before testing

**After Your Test:**
- Apply pressure to the puncture site
- Keep the bandage on for a few hours
- Avoid heavy lifting with that arm

**Remember:** This AI assistant provides educational information only. Always consult your healthcare provider for medical advice."""
        ]
        
        return random.choice(responses)
    
    def get_default_response(self):
        """Provide default response when intent is unclear"""
        responses = [
            """I'm here to help you understand blood test results and parameters. You can ask me about:

- **Hemoglobin levels** and anemia
- **Platelet counts** and bleeding disorders  
- **White blood cell counts** and infections
- **Red blood cell counts** and oxygen transport
- **General blood test information**

What would you like to know about?""",

            """I specialize in explaining blood test results and medical parameters. Feel free to ask me about:

✅ Normal ranges for blood parameters
✅ What high or low values might mean
✅ Symptoms associated with abnormal results
✅ General health information

**Remember:** I provide educational information only. Always consult your healthcare provider for medical advice.

What specific question do you have?""",

            """I'm your AI medical assistant focused on blood test interpretation. I can help explain:

🩸 **Blood Parameters:** Hemoglobin, platelets, WBC, RBC
🔍 **Test Results:** What they mean for your health  
📊 **Reference Ranges:** Normal vs. abnormal values
⚕️ **Health Insights:** General medical information

What would you like to learn about today?"""
        ]
        
        return random.choice(responses)
    
    def get_conversation_history(self):
        """Return conversation history"""
        return self.conversation_history
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
