"""
Local Medical Knowledge Base for RAG
Temporary solution when Gemini API quota is exceeded
"""

MEDICAL_KNOWLEDGE = {
    # Common symptoms and conditions
    "headache": {
        "conditions": [
            {
                "condition": "Tension Headache",
                "confidence": 75,
                "description": "Most common type of headache, often caused by stress, poor posture, or muscle tension in the neck and shoulders.",
                "severity": "mild"
            },
            {
                "condition": "Migraine",
                "confidence": 60,
                "description": "Severe headache often accompanied by nausea, sensitivity to light and sound. May last 4-72 hours.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Ibuprofen (Advil, Motrin)",
                "purpose": "Reduces pain and inflammation",
                "dosage": "200-400mg every 4-6 hours",
                "duration": "Up to 3 days. See doctor if pain persists",
                "warnings": "Do not take on empty stomach. Avoid if you have stomach ulcers or kidney problems."
            },
            {
                "name": "Acetaminophen (Tylenol)",
                "purpose": "Pain relief",
                "dosage": "500-1000mg every 4-6 hours (max 3000mg/day)",
                "duration": "Up to 10 days",
                "warnings": "Do not exceed recommended dose. Avoid alcohol. Not for liver disease."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Cold/Warm Compress",
                "instructions": "Apply cold compress to forehead or warm compress to neck for 15-20 minutes",
                "effectiveness": "Helps relax muscles and reduce pain",
                "precautions": "Don't apply ice directly to skin"
            },
            {
                "remedy": "Hydration",
                "instructions": "Drink 8-10 glasses of water throughout the day",
                "effectiveness": "Dehydration is a common headache trigger",
                "precautions": "None"
            },
            {
                "remedy": "Rest in Dark, Quiet Room",
                "instructions": "Lie down in a dark, quiet room for 30 minutes to 1 hour",
                "effectiveness": "Reduces sensory stimulation and allows muscles to relax",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "Blood Pressure Check", "reason": "Rule out hypertension", "urgency": "routine"},
            {"test": "Eye Examination", "reason": "Check for vision problems", "urgency": "routine"}
        ],
        "specialists": ["Neurologist", "General Physician"],
        "emergency_level": "normal"
    },
    
    "fever": {
        "conditions": [
            {
                "condition": "Viral Infection",
                "confidence": 70,
                "description": "Common viral infections like flu or cold can cause fever. Usually resolves in 3-5 days.",
                "severity": "mild"
            },
            {
                "condition": "Bacterial Infection",
                "confidence": 50,
                "description": "May require antibiotics. See doctor if fever persists beyond 3 days.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Acetaminophen (Tylenol)",
                "purpose": "Reduces fever and relieves pain",
                "dosage": "500-1000mg every 4-6 hours",
                "duration": "Until fever subsides, max 3 days without doctor",
                "warnings": "Do not exceed 3000mg per day. Avoid alcohol."
            },
            {
                "name": "Ibuprofen (Advil)",
                "purpose": "Reduces fever and inflammation",
                "dosage": "200-400mg every 4-6 hours",
                "duration": "Until fever subsides",
                "warnings": "Take with food. Not for children under 6 months."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Stay Hydrated",
                "instructions": "Drink plenty of water, clear broths, or electrolyte drinks. Aim for 8-10 glasses daily",
                "effectiveness": "Prevents dehydration and helps body fight infection",
                "precautions": "Avoid caffeinated or alcoholic beverages"
            },
            {
                "remedy": "Rest",
                "instructions": "Get plenty of sleep and avoid strenuous activities",
                "effectiveness": "Allows immune system to fight infection effectively",
                "precautions": "None"
            },
            {
                "remedy": "Lukewarm Bath",
                "instructions": "Take a lukewarm (not cold) bath or sponge bath",
                "effectiveness": "Helps reduce body temperature naturally",
                "precautions": "Never use cold water or alcohol baths"
            }
        ],
        "tests": [
            {"test": "Complete Blood Count (CBC)", "reason": "Check for infection", "urgency": "routine"},
            {"test": "Throat Swab", "reason": "If sore throat present", "urgency": "routine"}
        ],
        "specialists": ["General Physician", "Internal Medicine"],
        "emergency_level": "normal"
    },
    
    "cough": {
        "conditions": [
            {
                "condition": "Common Cold",
                "confidence": 65,
                "description": "Viral infection causing cough, usually with runny nose and mild fever. Resolves in 7-10 days.",
                "severity": "mild"
            },
            {
                "condition": "Bronchitis",
                "confidence": 55,
                "description": "Inflammation of bronchial tubes, often following a cold. May produce mucus.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Dextromethorphan (Robitussin DM)",
                "purpose": "Suppresses cough reflex",
                "dosage": "10-20mg every 4 hours (max 120mg/day)",
                "duration": "Up to 7 days",
                "warnings": "Do not use with MAO inhibitors. May cause drowsiness."
            },
            {
                "name": "Guaifenesin (Mucinex)",
                "purpose": "Loosens mucus and makes cough more productive",
                "dosage": "200-400mg every 4 hours",
                "duration": "Up to 7 days",
                "warnings": "Drink plenty of water. See doctor if cough persists."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Honey and Warm Water",
                "instructions": "Mix 1-2 tablespoons of honey in warm water or tea. Drink 2-3 times daily",
                "effectiveness": "Soothes throat and has natural antibacterial properties",
                "precautions": "Not for children under 1 year old"
            },
            {
                "remedy": "Steam Inhalation",
                "instructions": "Inhale steam from hot water for 10-15 minutes, 2-3 times daily",
                "effectiveness": "Loosens mucus and soothes airways",
                "precautions": "Be careful not to burn yourself with hot water"
            },
            {
                "remedy": "Elevate Head While Sleeping",
                "instructions": "Use extra pillows to keep head elevated",
                "effectiveness": "Reduces post-nasal drip and nighttime coughing",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "Chest X-ray", "reason": "If cough persists beyond 3 weeks", "urgency": "routine"},
            {"test": "Sputum Culture", "reason": "If producing colored mucus", "urgency": "routine"}
        ],
        "specialists": ["Pulmonologist", "General Physician"],
        "emergency_level": "normal"
    },
    
    "stomach pain": {
        "conditions": [
            {
                "condition": "Indigestion",
                "confidence": 60,
                "description": "Discomfort in upper abdomen, often after eating. Usually mild and temporary.",
                "severity": "mild"
            },
            {
                "condition": "Gastritis",
                "confidence": 50,
                "description": "Inflammation of stomach lining. May cause burning pain, nausea.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Antacids (Tums, Rolaids)",
                "purpose": "Neutralizes stomach acid",
                "dosage": "2-4 tablets as needed",
                "duration": "As needed, max 2 weeks without doctor",
                "warnings": "May interfere with other medications. Space out doses."
            },
            {
                "name": "Famotidine (Pepcid AC)",
                "purpose": "Reduces stomach acid production",
                "dosage": "10-20mg once or twice daily",
                "duration": "Up to 14 days",
                "warnings": "Take 15-60 minutes before eating. Consult doctor if symptoms persist."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Ginger Tea",
                "instructions": "Steep fresh ginger slices in hot water for 10 minutes. Drink 2-3 times daily",
                "effectiveness": "Natural anti-inflammatory, aids digestion",
                "precautions": "May interact with blood thinners"
            },
            {
                "remedy": "BRAT Diet",
                "instructions": "Eat Bananas, Rice, Applesauce, Toast for 24-48 hours",
                "effectiveness": "Easy to digest, helps settle stomach",
                "precautions": "Not nutritionally complete for long-term use"
            },
            {
                "remedy": "Avoid Trigger Foods",
                "instructions": "Avoid spicy, fatty, acidic foods and caffeine for a few days",
                "effectiveness": "Reduces stomach irritation",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "H. pylori Test", "reason": "Check for bacterial infection", "urgency": "routine"},
            {"test": "Ultrasound", "reason": "If pain is severe or persistent", "urgency": "urgent"}
        ],
        "specialists": ["Gastroenterologist", "General Physician"],
        "emergency_level": "normal"
    },
    
    "heart attack": {
        "conditions": [
            {
                "condition": "Myocardial Infarction (Heart Attack)",
                "confidence": 90,
                "description": "MEDICAL EMERGENCY! Blocked blood flow to heart muscle. Requires immediate medical attention.",
                "severity": "severe"
            }
        ],
        "medications": [],
        "home_remedies": [],
        "tests": [
            {"test": "ECG", "reason": "Immediate cardiac assessment", "urgency": "emergency"},
            {"test": "Cardiac Enzymes", "reason": "Confirm heart damage", "urgency": "emergency"}
        ],
        "specialists": ["Cardiologist", "Emergency Medicine"],
        "emergency_level": "critical",
        "critical_flags": [
            "CALL 911 IMMEDIATELY",
            "Chew aspirin if available and not allergic",
            "Do not drive yourself to hospital",
            "Stay calm and rest while waiting for ambulance"
        ]
    },
    
    "chest pain": {
        "conditions": [
            {
                "condition": "Possible Cardiac Event",
                "confidence": 70,
                "description": "Chest pain can indicate heart problems. Seek immediate medical attention if severe or accompanied by shortness of breath.",
                "severity": "severe"
            }
        ],
        "medications": [],
        "home_remedies": [],
        "tests": [
            {"test": "ECG", "reason": "Rule out heart attack", "urgency": "emergency"},
            {"test": "Chest X-ray", "reason": "Check lungs and heart", "urgency": "urgent"}
        ],
        "specialists": ["Cardiologist", "Emergency Medicine"],
        "emergency_level": "high",
        "critical_flags": [
            "Seek immediate medical attention",
            "Do not ignore chest pain",
            "Call emergency services if pain is severe or spreading"
        ]
    }
}

def get_diagnosis_from_local_knowledge(symptoms_text):
    """
    Get diagnosis from local medical knowledge base
    """
    symptoms_lower = symptoms_text.lower()
    
    # Check for emergency keywords first
    emergency_keywords = ["heart attack", "chest pain", "stroke", "can't breathe", "difficulty breathing"]
    for keyword in emergency_keywords:
        if keyword in symptoms_lower:
            if keyword in MEDICAL_KNOWLEDGE:
                return MEDICAL_KNOWLEDGE[keyword]
    
    # Check for common symptoms
    for symptom_key in MEDICAL_KNOWLEDGE.keys():
        if symptom_key in symptoms_lower:
            return MEDICAL_KNOWLEDGE[symptom_key]
    
    # Default response if no match
    return {
        "conditions": [{
            "condition": "General Health Concern",
            "confidence": 50,
            "description": "Based on your symptoms, a medical evaluation is recommended. Please consult a healthcare professional.",
            "severity": "moderate"
        }],
        "medications": [],
        "home_remedies": [{
            "remedy": "Rest and Hydration",
            "instructions": "Get adequate rest and drink plenty of water",
            "effectiveness": "Supports overall health and recovery",
            "precautions": "None"
        }],
        "tests": [{
            "test": "General Physical Examination",
            "reason": "Comprehensive health assessment",
            "urgency": "routine"
        }],
        "specialists": ["General Physician"],
        "emergency_level": "normal"
    }
