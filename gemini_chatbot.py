#!/usr/bin/env python3
"""
Google Gemini Medical Chatbot
Using Google Gemini API for medical assistance
"""

import requests
import json
import time
from datetime import datetime
import pandas as pd

class GeminiMedicalChatbot:
    def __init__(self):
        self.name = "Dr. AI Assistant (Powered by Gemini)"
        self.conversation_history = []
        
        # Google Gemini configuration
        self.api_key = "AIzaSyD4xwkpeNMWhaicQ10j_BaAzxXIxTI9fns"
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent?key={self.api_key}"
        self.model = "gemini-1.5-flash-latest"
        
        # Medical knowledge base for fallback responses
        self.knowledge_base = {
            'reference_ranges': {
                'hemoglobin': {'male': (13.5, 17.5), 'female': (12.0, 16.0)},
                'platelet_count': (150000, 450000),
                'white_blood_cells': (4000, 11000),
                'red_blood_cells': {'male': (4.5, 6.0), 'female': (4.0, 5.5)},
                'mcv': (80, 100),
                'mch': (27, 33),
                'mchc': (32, 36)
            }
        }

    def call_gemini_api(self, messages):
        """Call Google Gemini API"""
        headers = {
            "Content-Type": "application/json"
        }
        
        # Convert messages format for Gemini API
        # Combine system and user messages into a single prompt
        prompt_text = ""
        for msg in messages:
            if msg["role"] == "system":
                prompt_text += f"System: {msg['content']}\n\n"
            elif msg["role"] == "user":
                prompt_text += f"User: {msg['content']}\n\n"
        
        prompt_text += "Assistant: "
        
        data = {
            "contents": [{
                "parts": [{
                    "text": prompt_text
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 400,
                "topP": 0.8,
                "topK": 10
            },
            "safetySettings": [
                {
                    "category": "HARM_CATEGORY_HARASSMENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_HATE_SPEECH",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                }
            ]
        }
        
        try:
            response = requests.post(self.url, headers=headers, json=data, timeout=30)
            if response.status_code == 200:
                result = response.json()
                if 'candidates' in result and len(result['candidates']) > 0:
                    content = result['candidates'][0]['content']['parts'][0]['text']
                    return content, None
                else:
                    return None, "No response generated"
            else:
                return None, f"API error: {response.status_code} - {response.text}"
        except Exception as e:
            return None, f"Request failed: {str(e)}"

    def analyze_blood_report(self, patient_data):
        """Analyze blood report and provide detailed insights"""
        analysis = {
            'patient_info': {
                'age': patient_data.get('Age', 'Not specified'),
                'gender': patient_data.get('Gender', 'Not specified'),
            },
            'parameters': {},
            'abnormal_count': 0,
            'severity': 'Normal'
        }
        
        # Analyze each parameter
        for param in ['Hemoglobin', 'Platelet_Count', 'White_Blood_Cells', 'Red_Blood_Cells', 'MCV', 'MCH', 'MCHC']:
            if param in patient_data:
                status, interpretation = self._analyze_parameter(param, patient_data[param], patient_data.get('Gender', 'Unknown'))
                analysis['parameters'][param] = {
                    'value': patient_data[param],
                    'status': status,
                    'interpretation': interpretation
                }
                if 'Normal' not in status:
                    analysis['abnormal_count'] += 1
        
        # Determine overall severity
        if analysis['abnormal_count'] == 0:
            analysis['severity'] = 'All parameters normal'
        elif analysis['abnormal_count'] <= 2:
            analysis['severity'] = 'Minor abnormalities detected'
        else:
            analysis['severity'] = 'Multiple abnormalities - medical attention recommended'
            
        return analysis

    def _analyze_parameter(self, parameter, value, gender):
        """Analyze individual blood parameter"""
        try:
            value = float(value)
        except:
            return "Invalid", "Cannot analyze - invalid value format"

        if parameter == 'Hemoglobin':
            ranges = self.knowledge_base['reference_ranges']['hemoglobin']
            if gender.lower() == 'male':
                low, high = ranges['male']
            else:
                low, high = ranges['female']
                
            if value < low:
                return "⚠️ Low", f"Below normal range ({low}-{high} g/dL). May indicate anemia."
            elif value > high:
                return "⚠️ High", f"Above normal range ({low}-{high} g/dL). May indicate polycythemia."
            else:
                return "✅ Normal", f"Within healthy range ({low}-{high} g/dL)."
        
        elif parameter == 'Platelet_Count':
            low, high = self.knowledge_base['reference_ranges']['platelet_count']
            if value < low:
                return "⚠️ Low", f"Below normal range ({low:,}-{high:,}/μL). Risk of bleeding."
            elif value > high:
                return "⚠️ High", f"Above normal range ({low:,}-{high:,}/μL). Risk of clotting."
            else:
                return "✅ Normal", f"Within healthy range ({low:,}-{high:,}/μL)."
        
        elif parameter == 'White_Blood_Cells':
            low, high = self.knowledge_base['reference_ranges']['white_blood_cells']
            if value < low:
                return "⚠️ Low", f"Below normal range ({low:,}-{high:,}/μL). Increased infection risk."
            elif value > high:
                return "⚠️ High", f"Above normal range ({low:,}-{high:,}/μL). May indicate infection."
            else:
                return "✅ Normal", f"Within healthy range ({low:,}-{high:,}/μL)."
        
        elif parameter == 'Red_Blood_Cells':
            ranges = self.knowledge_base['reference_ranges']['red_blood_cells']
            if gender.lower() == 'male':
                low, high = ranges['male']
            else:
                low, high = ranges['female']
                
            if value < low:
                return "⚠️ Low", f"Below normal range ({low}-{high} M/μL). May indicate anemia."
            elif value > high:
                return "⚠️ High", f"Above normal range ({low}-{high} M/μL). May indicate polycythemia."
            else:
                return "✅ Normal", f"Within healthy range ({low}-{high} M/μL)."
        
        return "❓ Unknown", "Parameter analysis not implemented yet."

    def generate_fallback_response(self, user_input, context=""):
        """Generate intelligent fallback responses using medical knowledge"""
        user_input_lower = user_input.lower()
        
        # Context-aware responses
        if context and "Patient Report Analysis" in context:
            # Extract abnormal findings from context
            if "Low" in context and "High" in context:
                response = "Based on your blood test results, you have both low and high values that need attention. "
            elif "Low" in context:
                response = "Your blood test shows some low values that may need attention. "
            elif "High" in context:
                response = "Your blood test shows some elevated values that should be evaluated. "
            else:
                response = "Your blood test results appear to be within normal ranges. "
            
            # Add specific advice based on question
            if any(word in user_input_lower for word in ['worried', 'concerned', 'scared', 'serious']):
                response += "While these results warrant attention, it's important not to panic. Many abnormal values can be addressed with proper medical care and lifestyle changes."
            elif 'hemoglobin' in user_input_lower or 'anemia' in user_input_lower:
                response += "Low hemoglobin (anemia) is common, especially in women. It can often be improved with dietary changes, iron supplements, or treating underlying causes."
            elif 'doctor' in user_input_lower or 'when' in user_input_lower:
                response += "I recommend scheduling an appointment with your healthcare provider to discuss these results and develop an appropriate treatment plan."
                
        else:
            # General medical information
            if 'hello' in user_input_lower or 'hi' in user_input_lower:
                response = "Hello! I'm your AI medical assistant specializing in blood test interpretation. I can help explain your results, discuss normal ranges, and provide general health information."
            elif 'hemoglobin' in user_input_lower:
                response = "Hemoglobin carries oxygen in your blood. Normal ranges are 13.5-17.5 g/dL for men and 12.0-16.0 g/dL for women. Low levels may indicate anemia, while high levels could suggest dehydration or blood disorders."
            elif 'platelet' in user_input_lower:
                response = "Platelets help your blood clot. Normal range is 150,000-450,000 per μL. Low counts increase bleeding risk, while high counts may increase clotting risk."
            else:
                response = "I can help you understand blood test parameters like hemoglobin, platelets, white blood cells, and red blood cells. What specific aspect of your results would you like to know about?"
        
        return f"🩺 {response}\n\n⚠️ **Important:** Always consult healthcare professionals for medical advice."

    def generate_response(self, user_input, patient_data=None):
        """Generate response - main method for compatibility with existing code"""
        return self.chat_with_report(user_input, patient_data)

    def chat_with_report(self, user_input, patient_data=None):
        """Main chat function with optional report data"""
        context = ""
        
        # If patient data is provided, analyze it and add to context
        if patient_data:
            analysis = self.analyze_blood_report(patient_data)
            
            context = f"""Patient Report Analysis:
Age: {analysis['patient_info']['age']}, Gender: {analysis['patient_info']['gender']}
Overall Status: {analysis['severity']}

Blood Parameters:"""
            
            for param, data in analysis['parameters'].items():
                context += f"\n- {param}: {data['value']} ({data['status']}) - {data['interpretation']}"
        
        # Prepare system prompt
        system_prompt = """You are a knowledgeable medical AI assistant specializing in blood test interpretation. 
        Provide clear, helpful information about blood parameters while always reminding users to consult healthcare professionals for medical advice.
        Keep responses concise but informative, around 3-4 sentences. Be empathetic and reassuring while being medically accurate."""
        
        # Prepare messages for API
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"{context}\n\nUser Question: {user_input}"}
        ]
        
        # Try API call
        response, error = self.call_gemini_api(messages)
        
        if response and len(response.strip()) > 10:
            # Successful API response
            final_response = f"🚀 {response}"
        else:
            # Fallback to rule-based response
            final_response = self.generate_fallback_response(user_input, context)
            if error:
                final_response += f"\n\n🔧 Note: AI service temporarily unavailable ({error[:50]})"
        
        # Add medical disclaimer if not present
        if "consult" not in final_response.lower():
            final_response += "\n\n⚠️ **Important:** Always consult qualified healthcare professionals for medical advice."
        
        # Store in history
        self.conversation_history.append({
            'timestamp': datetime.now().strftime("%H:%M:%S"),
            'user': user_input,
            'bot': final_response,
            'has_report_data': patient_data is not None
        })
        
        return final_response

    def get_conversation_history(self):
        """Return conversation history"""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    def get_provider_status(self):
        """Get AI service status"""
        # Test API connection
        test_messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello"}
        ]
        
        response, error = self.call_gemini_api(test_messages)
        
        if response:
            return {"Google Gemini API": "✅ Connected & Working"}
        else:
            return {"Google Gemini API": f"❌ Error: {error}"}

# Test function
def main():
    print("🩹 Google Gemini Medical Chatbot Test")
    print("=" * 50)
    
    chatbot = GeminiMedicalChatbot()
    
    # Test provider status
    print("\n🔧 Provider Status:")
    status = chatbot.get_provider_status()
    for provider, status_msg in status.items():
        print(f"   {provider}: {status_msg}")
    
    # Test with sample data
    sample_patient = {
        'Age': 32, 'Gender': 'Male', 'Hemoglobin': 11.2,
        'Platelet_Count': 180000, 'White_Blood_Cells': 8500,
        'Red_Blood_Cells': 4.2, 'MCV': 85, 'MCH': 28, 'MCHC': 34
    }
    
    test_questions = [
        "Hello, can you help me understand my blood test?",
        "My hemoglobin is 11.2, is that concerning for a man?",
        "What should I do about these results?"
    ]
    
    print(f"\n💬 Testing with sample questions:")
    for i, question in enumerate(test_questions, 1):
        print(f"\n[{i}] 👤 {question}")
        response = chatbot.generate_response(question, sample_patient if i > 1 else None)
        print(f"🤖 {response}")
        time.sleep(1)  # Rate limiting

if __name__ == "__main__":
    main()
