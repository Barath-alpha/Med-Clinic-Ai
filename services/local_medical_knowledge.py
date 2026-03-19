"""
Local Medical Knowledge Base for RAG
Comprehensive medical dataset compiled from trusted medical sources
Provides instant diagnosis when Gemini API is unavailable
"""

MEDICAL_KNOWLEDGE = {
    # ========== NEUROLOGICAL CONDITIONS ==========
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
    
    # ========== RESPIRATORY CONDITIONS ==========
    "sore throat": {
        "conditions": [
            {
                "condition": "Viral Pharyngitis",
                "confidence": 70,
                "description": "Inflammation of the throat caused by viral infection. Usually resolves in 5-7 days.",
                "severity": "mild"
            },
            {
                "condition": "Strep Throat",
                "confidence": 50,
                "description": "Bacterial infection requiring antibiotics. See doctor if severe pain or fever.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Throat Lozenges (Cepacol, Chloraseptic)",
                "purpose": "Numbs throat pain temporarily",
                "dosage": "1 lozenge every 2 hours as needed",
                "duration": "Up to 7 days",
                "warnings": "Not for children under 5. Don't exceed recommended dose."
            },
            {
                "name": "Ibuprofen (Advil)",
                "purpose": "Reduces pain and inflammation",
                "dosage": "200-400mg every 4-6 hours",
                "duration": "Until symptoms improve",
                "warnings": "Take with food. Not for stomach ulcers."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Warm Salt Water Gargle",
                "instructions": "Mix 1/2 teaspoon salt in warm water. Gargle 3-4 times daily",
                "effectiveness": "Reduces inflammation and kills bacteria",
                "precautions": "Don't swallow the salt water"
            },
            {
                "remedy": "Honey and Lemon Tea",
                "instructions": "Mix 1 tablespoon honey and lemon juice in warm water",
                "effectiveness": "Soothes throat and provides antibacterial benefits",
                "precautions": "Not for children under 1 year"
            }
        ],
        "tests": [
            {"test": "Rapid Strep Test", "reason": "Rule out strep throat", "urgency": "routine"},
            {"test": "Throat Culture", "reason": "If rapid test negative but symptoms persist", "urgency": "routine"}
        ],
        "specialists": ["ENT Specialist", "General Physician"],
        "emergency_level": "normal"
    },
    
    "cold": {
        "conditions": [
            {
                "condition": "Common Cold (Rhinovirus)",
                "confidence": 80,
                "description": "Viral upper respiratory infection. Symptoms include runny nose, sneezing, mild cough. Resolves in 7-10 days.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Pseudoephedrine (Sudafed)",
                "purpose": "Relieves nasal congestion",
                "dosage": "30-60mg every 4-6 hours",
                "duration": "Up to 7 days",
                "warnings": "May cause insomnia. Not for high blood pressure or heart disease."
            },
            {
                "name": "Diphenhydramine (Benadryl)",
                "purpose": "Reduces runny nose and sneezing",
                "dosage": "25-50mg every 4-6 hours",
                "duration": "As needed",
                "warnings": "Causes drowsiness. Don't drive or operate machinery."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Vitamin C and Zinc",
                "instructions": "Take 1000mg Vitamin C and 15mg Zinc daily",
                "effectiveness": "May reduce duration of cold symptoms",
                "precautions": "Don't exceed recommended doses"
            },
            {
                "remedy": "Chicken Soup",
                "instructions": "Consume warm chicken soup 2-3 times daily",
                "effectiveness": "Provides hydration and anti-inflammatory benefits",
                "precautions": "None"
            }
        ],
        "tests": [],
        "specialists": ["General Physician"],
        "emergency_level": "normal"
    },
    
    "flu": {
        "conditions": [
            {
                "condition": "Influenza",
                "confidence": 75,
                "description": "Viral infection with sudden onset of fever, body aches, fatigue. More severe than common cold.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Acetaminophen (Tylenol)",
                "purpose": "Reduces fever and body aches",
                "dosage": "500-1000mg every 4-6 hours",
                "duration": "Until fever subsides",
                "warnings": "Max 3000mg/day. Avoid alcohol."
            },
            {
                "name": "Oseltamivir (Tamiflu) - Prescription",
                "purpose": "Antiviral medication",
                "dosage": "Consult doctor - must start within 48 hours of symptoms",
                "duration": "5 days",
                "warnings": "Prescription only. Most effective if started early."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Complete Bed Rest",
                "instructions": "Stay in bed and avoid all strenuous activities for 3-5 days",
                "effectiveness": "Allows immune system to fight infection",
                "precautions": "None"
            },
            {
                "remedy": "Electrolyte Drinks",
                "instructions": "Drink sports drinks or oral rehydration solutions",
                "effectiveness": "Prevents dehydration from fever and sweating",
                "precautions": "Avoid sugary drinks"
            }
        ],
        "tests": [
            {"test": "Rapid Flu Test", "reason": "Confirm influenza diagnosis", "urgency": "urgent"}
        ],
        "specialists": ["General Physician", "Internal Medicine"],
        "emergency_level": "moderate"
    },
    
    "allergies": {
        "conditions": [
            {
                "condition": "Allergic Rhinitis (Hay Fever)",
                "confidence": 70,
                "description": "Allergic reaction to pollen, dust, or other allergens causing sneezing, itchy eyes, runny nose.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Loratadine (Claritin)",
                "purpose": "Non-drowsy antihistamine for allergy relief",
                "dosage": "10mg once daily",
                "duration": "As needed during allergy season",
                "warnings": "May take 1-3 hours to work. Generally well-tolerated."
            },
            {
                "name": "Cetirizine (Zyrtec)",
                "purpose": "Antihistamine for allergy symptoms",
                "dosage": "10mg once daily",
                "duration": "As needed",
                "warnings": "May cause mild drowsiness in some people."
            },
            {
                "name": "Fluticasone Nasal Spray (Flonase)",
                "purpose": "Reduces nasal inflammation",
                "dosage": "2 sprays per nostril once daily",
                "duration": "Daily during allergy season",
                "warnings": "May take several days for full effect."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Saline Nasal Rinse",
                "instructions": "Use neti pot or saline spray 2-3 times daily",
                "effectiveness": "Flushes out allergens and mucus",
                "precautions": "Use distilled or boiled water only"
            },
            {
                "remedy": "Keep Windows Closed",
                "instructions": "During high pollen days, keep windows closed and use AC",
                "effectiveness": "Reduces exposure to outdoor allergens",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "Allergy Skin Test", "reason": "Identify specific allergens", "urgency": "routine"}
        ],
        "specialists": ["Allergist", "ENT Specialist"],
        "emergency_level": "normal"
    },
    
    "asthma": {
        "conditions": [
            {
                "condition": "Asthma Attack",
                "confidence": 75,
                "description": "Narrowing of airways causing difficulty breathing, wheezing, chest tightness.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Albuterol Inhaler (Rescue Inhaler) - Prescription",
                "purpose": "Quick relief for asthma symptoms",
                "dosage": "2 puffs every 4-6 hours as needed",
                "duration": "As needed for symptoms",
                "warnings": "Prescription required. If using more than 2x/week, see doctor."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Breathing Exercises",
                "instructions": "Practice pursed-lip breathing: inhale through nose, exhale slowly through pursed lips",
                "effectiveness": "Helps control breathing during mild symptoms",
                "precautions": "Not a substitute for medication during attacks"
            },
            {
                "remedy": "Avoid Triggers",
                "instructions": "Identify and avoid asthma triggers (smoke, dust, cold air, exercise)",
                "effectiveness": "Prevents asthma attacks",
                "precautions": "Keep rescue inhaler always available"
            }
        ],
        "tests": [
            {"test": "Spirometry", "reason": "Measure lung function", "urgency": "routine"},
            {"test": "Peak Flow Monitoring", "reason": "Track asthma control", "urgency": "routine"}
        ],
        "specialists": ["Pulmonologist", "Allergist"],
        "emergency_level": "high",
        "critical_flags": [
            "Seek immediate help if: severe difficulty breathing, blue lips/face, rescue inhaler not helping"
        ]
    },
    
    # ========== MUSCULOSKELETAL CONDITIONS ==========
    "back pain": {
        "conditions": [
            {
                "condition": "Muscle Strain",
                "confidence": 70,
                "description": "Overuse or injury to back muscles. Usually improves with rest and pain relief.",
                "severity": "mild"
            },
            {
                "condition": "Herniated Disc",
                "confidence": 40,
                "description": "Disc pressing on nerve, may cause leg pain or numbness. See doctor if severe.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Ibuprofen (Advil, Motrin)",
                "purpose": "Reduces pain and inflammation",
                "dosage": "400-600mg every 6-8 hours",
                "duration": "Up to 10 days",
                "warnings": "Take with food. Not for stomach ulcers or kidney disease."
            },
            {
                "name": "Acetaminophen (Tylenol)",
                "purpose": "Pain relief",
                "dosage": "500-1000mg every 4-6 hours",
                "duration": "As needed",
                "warnings": "Max 3000mg/day. Avoid alcohol."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Ice and Heat Therapy",
                "instructions": "Ice for first 48 hours (20 min every 2-3 hours), then heat",
                "effectiveness": "Reduces inflammation and relaxes muscles",
                "precautions": "Don't apply ice directly to skin"
            },
            {
                "remedy": "Gentle Stretching",
                "instructions": "Gentle back stretches 2-3 times daily after initial pain subsides",
                "effectiveness": "Improves flexibility and reduces stiffness",
                "precautions": "Stop if pain increases"
            },
            {
                "remedy": "Proper Posture",
                "instructions": "Maintain good posture when sitting and standing",
                "effectiveness": "Prevents further strain",
                "precautions": "Use lumbar support when sitting"
            }
        ],
        "tests": [
            {"test": "X-ray", "reason": "If pain persists beyond 6 weeks", "urgency": "routine"},
            {"test": "MRI", "reason": "If neurological symptoms present", "urgency": "urgent"}
        ],
        "specialists": ["Orthopedist", "Physical Therapist", "Chiropractor"],
        "emergency_level": "normal"
    },
    
    "joint pain": {
        "conditions": [
            {
                "condition": "Osteoarthritis",
                "confidence": 60,
                "description": "Wear and tear of joint cartilage, common with aging. Causes stiffness and pain.",
                "severity": "moderate"
            },
            {
                "condition": "Rheumatoid Arthritis",
                "confidence": 40,
                "description": "Autoimmune condition causing joint inflammation. Requires medical management.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Naproxen (Aleve)",
                "purpose": "Reduces pain and inflammation",
                "dosage": "220-440mg every 8-12 hours",
                "duration": "Up to 10 days without doctor",
                "warnings": "Take with food. Not for heart disease or kidney problems."
            },
            {
                "name": "Topical Diclofenac (Voltaren Gel)",
                "purpose": "Localized pain relief",
                "dosage": "Apply to affected joint 4 times daily",
                "duration": "Up to 21 days",
                "warnings": "Wash hands after application. Avoid eyes and mucous membranes."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Low-Impact Exercise",
                "instructions": "Swimming, walking, or cycling for 30 minutes daily",
                "effectiveness": "Strengthens muscles around joints, reduces stiffness",
                "precautions": "Start slowly and increase gradually"
            },
            {
                "remedy": "Weight Management",
                "instructions": "Maintain healthy weight to reduce joint stress",
                "effectiveness": "Reduces load on weight-bearing joints",
                "precautions": "Consult doctor before starting weight loss program"
            }
        ],
        "tests": [
            {"test": "X-ray", "reason": "Assess joint damage", "urgency": "routine"},
            {"test": "Rheumatoid Factor Test", "reason": "Rule out rheumatoid arthritis", "urgency": "routine"}
        ],
        "specialists": ["Rheumatologist", "Orthopedist"],
        "emergency_level": "normal"
    },
    
    # ========== DIGESTIVE CONDITIONS ==========
    "nausea": {
        "conditions": [
            {
                "condition": "Gastroenteritis",
                "confidence": 65,
                "description": "Stomach flu causing nausea, vomiting, sometimes diarrhea. Usually viral.",
                "severity": "mild"
            },
            {
                "condition": "Food Poisoning",
                "confidence": 55,
                "description": "Contaminated food causing sudden nausea and vomiting.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Bismuth Subsalicylate (Pepto-Bismol)",
                "purpose": "Relieves nausea and upset stomach",
                "dosage": "2 tablespoons or 2 tablets every 30-60 minutes as needed",
                "duration": "Up to 2 days",
                "warnings": "May cause black stools (harmless). Not for children with flu symptoms."
            },
            {
                "name": "Meclizine (Dramamine)",
                "purpose": "Prevents and treats nausea",
                "dosage": "25-50mg every 24 hours",
                "duration": "As needed",
                "warnings": "May cause drowsiness."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Ginger",
                "instructions": "Drink ginger tea or chew crystallized ginger",
                "effectiveness": "Natural anti-nausea properties",
                "precautions": "May interact with blood thinners"
            },
            {
                "remedy": "Clear Liquids",
                "instructions": "Sip clear liquids (water, broth, clear soda) slowly",
                "effectiveness": "Prevents dehydration without overwhelming stomach",
                "precautions": "Avoid solid foods until nausea subsides"
            }
        ],
        "tests": [
            {"test": "Stool Culture", "reason": "If diarrhea present and severe", "urgency": "routine"}
        ],
        "specialists": ["Gastroenterologist", "General Physician"],
        "emergency_level": "normal"
    },
    
    "diarrhea": {
        "conditions": [
            {
                "condition": "Viral Gastroenteritis",
                "confidence": 70,
                "description": "Stomach virus causing loose, watery stools. Usually resolves in 2-3 days.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Loperamide (Imodium)",
                "purpose": "Slows bowel movements",
                "dosage": "2mg after first loose stool, then 1mg after each subsequent stool (max 8mg/day)",
                "duration": "Up to 2 days",
                "warnings": "Don't use if fever or bloody stools present. See doctor if no improvement."
            },
            {
                "name": "Oral Rehydration Solution (Pedialyte)",
                "purpose": "Replaces lost fluids and electrolytes",
                "dosage": "Drink frequently throughout the day",
                "duration": "Until diarrhea resolves",
                "warnings": "Essential to prevent dehydration"
            }
        ],
        "home_remedies": [
            {
                "remedy": "BRAT Diet",
                "instructions": "Eat Bananas, Rice, Applesauce, Toast for 24-48 hours",
                "effectiveness": "Easy to digest, helps firm up stools",
                "precautions": "Return to normal diet gradually"
            },
            {
                "remedy": "Probiotics",
                "instructions": "Take probiotic supplement or eat yogurt with live cultures",
                "effectiveness": "Restores healthy gut bacteria",
                "precautions": "Choose products with multiple strains"
            }
        ],
        "tests": [
            {"test": "Stool Culture", "reason": "If bloody diarrhea or lasts >3 days", "urgency": "urgent"}
        ],
        "specialists": ["Gastroenterologist"],
        "emergency_level": "normal"
    },
    
    "constipation": {
        "conditions": [
            {
                "condition": "Functional Constipation",
                "confidence": 75,
                "description": "Difficulty passing stools, often due to diet, dehydration, or lack of exercise.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Polyethylene Glycol (MiraLAX)",
                "purpose": "Osmotic laxative that softens stools",
                "dosage": "17g (1 capful) in 8oz water once daily",
                "duration": "Up to 7 days",
                "warnings": "Drink plenty of water. See doctor if no improvement."
            },
            {
                "name": "Docusate (Colace)",
                "purpose": "Stool softener",
                "dosage": "100-300mg daily",
                "duration": "As needed",
                "warnings": "Works best with adequate fluid intake."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Increase Fiber Intake",
                "instructions": "Eat 25-30g fiber daily (fruits, vegetables, whole grains)",
                "effectiveness": "Adds bulk to stools and promotes regularity",
                "precautions": "Increase gradually to avoid gas"
            },
            {
                "remedy": "Drink More Water",
                "instructions": "Drink at least 8 glasses of water daily",
                "effectiveness": "Softens stools and aids digestion",
                "precautions": "None"
            },
            {
                "remedy": "Regular Exercise",
                "instructions": "30 minutes of moderate activity daily",
                "effectiveness": "Stimulates bowel movements",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "Colonoscopy", "reason": "If chronic or blood in stool", "urgency": "routine"}
        ],
        "specialists": ["Gastroenterologist"],
        "emergency_level": "normal"
    },
    
    # ========== URINARY CONDITIONS ==========
    "urinary tract infection": {
        "conditions": [
            {
                "condition": "UTI (Cystitis)",
                "confidence": 80,
                "description": "Bacterial infection of bladder causing burning urination, frequent urges, cloudy urine.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Phenazopyridine (AZO, Uristat)",
                "purpose": "Relieves urinary pain and burning",
                "dosage": "200mg 3 times daily after meals",
                "duration": "Up to 2 days",
                "warnings": "Only for symptom relief. See doctor for antibiotics. Will turn urine orange."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Drink Plenty of Water",
                "instructions": "Drink 8-10 glasses of water daily",
                "effectiveness": "Flushes bacteria from urinary tract",
                "precautions": "None"
            },
            {
                "remedy": "Cranberry Juice",
                "instructions": "Drink 100% cranberry juice (not cocktail) 2-3 times daily",
                "effectiveness": "May prevent bacteria from adhering to bladder wall",
                "precautions": "Not a substitute for antibiotics"
            }
        ],
        "tests": [
            {"test": "Urinalysis", "reason": "Confirm UTI diagnosis", "urgency": "urgent"},
            {"test": "Urine Culture", "reason": "Identify specific bacteria", "urgency": "urgent"}
        ],
        "specialists": ["Urologist", "General Physician"],
        "emergency_level": "moderate",
        "critical_flags": [
            "See doctor within 24 hours - antibiotics required",
            "Seek immediate care if: fever, back pain, vomiting (may indicate kidney infection)"
        ]
    },
    
    # ========== SKIN CONDITIONS ==========
    "skin rash": {
        "conditions": [
            {
                "condition": "Contact Dermatitis",
                "confidence": 60,
                "description": "Skin reaction to irritant or allergen causing redness, itching.",
                "severity": "mild"
            },
            {
                "condition": "Eczema",
                "confidence": 50,
                "description": "Chronic skin condition causing dry, itchy patches.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Hydrocortisone Cream 1%",
                "purpose": "Reduces inflammation and itching",
                "dosage": "Apply thin layer to affected area 2-3 times daily",
                "duration": "Up to 7 days",
                "warnings": "Don't use on face or broken skin without doctor approval."
            },
            {
                "name": "Diphenhydramine (Benadryl)",
                "purpose": "Relieves itching",
                "dosage": "25-50mg every 4-6 hours",
                "duration": "As needed",
                "warnings": "Causes drowsiness."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Oatmeal Bath",
                "instructions": "Add colloidal oatmeal to lukewarm bath, soak 15-20 minutes",
                "effectiveness": "Soothes itchy, irritated skin",
                "precautions": "Use lukewarm, not hot water"
            },
            {
                "remedy": "Moisturize Frequently",
                "instructions": "Apply fragrance-free moisturizer 2-3 times daily",
                "effectiveness": "Prevents dryness and itching",
                "precautions": "Apply while skin is still damp"
            }
        ],
        "tests": [
            {"test": "Patch Test", "reason": "Identify allergens", "urgency": "routine"}
        ],
        "specialists": ["Dermatologist"],
        "emergency_level": "normal"
    },
    
    # ========== MENTAL HEALTH CONDITIONS ==========
    "insomnia": {
        "conditions": [
            {
                "condition": "Acute Insomnia",
                "confidence": 70,
                "description": "Difficulty falling or staying asleep, often stress-related.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Melatonin",
                "purpose": "Natural sleep aid",
                "dosage": "1-3mg 30 minutes before bedtime",
                "duration": "As needed",
                "warnings": "Start with lowest dose. May cause morning grogginess."
            },
            {
                "name": "Diphenhydramine (Benadryl, Unisom)",
                "purpose": "Sleep aid",
                "dosage": "25-50mg at bedtime",
                "duration": "Occasional use only",
                "warnings": "Not for long-term use. Causes next-day drowsiness."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Sleep Hygiene",
                "instructions": "Keep regular sleep schedule, dark cool room, no screens 1 hour before bed",
                "effectiveness": "Improves sleep quality naturally",
                "precautions": "Consistency is key"
            },
            {
                "remedy": "Relaxation Techniques",
                "instructions": "Practice deep breathing, progressive muscle relaxation, or meditation",
                "effectiveness": "Reduces stress and promotes sleep",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "Sleep Study", "reason": "If chronic insomnia persists", "urgency": "routine"}
        ],
        "specialists": ["Sleep Medicine Specialist", "Psychiatrist"],
        "emergency_level": "normal"
    },
    
    "anxiety": {
        "conditions": [
            {
                "condition": "Generalized Anxiety",
                "confidence": 65,
                "description": "Excessive worry, restlessness, difficulty concentrating.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "L-Theanine (Supplement)",
                "purpose": "Promotes relaxation without drowsiness",
                "dosage": "200mg 1-2 times daily",
                "duration": "As needed",
                "warnings": "Generally safe. Consult doctor if on other medications."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Deep Breathing Exercises",
                "instructions": "Practice 4-7-8 breathing: inhale 4 counts, hold 7, exhale 8",
                "effectiveness": "Activates relaxation response",
                "precautions": "None"
            },
            {
                "remedy": "Regular Exercise",
                "instructions": "30 minutes of moderate exercise most days",
                "effectiveness": "Reduces anxiety and improves mood",
                "precautions": "Start gradually"
            },
            {
                "remedy": "Limit Caffeine",
                "instructions": "Reduce or eliminate caffeine intake",
                "effectiveness": "Caffeine can worsen anxiety symptoms",
                "precautions": "Taper gradually to avoid withdrawal"
            }
        ],
        "tests": [],
        "specialists": ["Psychiatrist", "Psychologist", "Therapist"],
        "emergency_level": "normal",
        "critical_flags": [
            "Seek immediate help if experiencing panic attacks, suicidal thoughts, or severe symptoms"
        ]
    },
    
    # ========== OTHER COMMON CONDITIONS ==========
    "dehydration": {
        "conditions": [
            {
                "condition": "Mild to Moderate Dehydration",
                "confidence": 75,
                "description": "Insufficient fluid intake causing thirst, dry mouth, fatigue, dark urine.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Oral Rehydration Solution (Pedialyte, Gatorade)",
                "purpose": "Replaces fluids and electrolytes",
                "dosage": "Drink frequently throughout the day",
                "duration": "Until symptoms resolve",
                "warnings": "Seek medical care if unable to keep fluids down"
            }
        ],
        "home_remedies": [
            {
                "remedy": "Water Intake",
                "instructions": "Drink 8-10 glasses of water daily, more if exercising or in heat",
                "effectiveness": "Restores hydration",
                "precautions": "Sip slowly if nauseous"
            },
            {
                "remedy": "Eat Water-Rich Foods",
                "instructions": "Consume watermelon, cucumbers, oranges, soups",
                "effectiveness": "Provides hydration and nutrients",
                "precautions": "None"
            }
        ],
        "tests": [],
        "specialists": ["General Physician"],
        "emergency_level": "normal"
    },
    
    "ear infection": {
        "conditions": [
            {
                "condition": "Otitis Media (Middle Ear Infection)",
                "confidence": 70,
                "description": "Bacterial or viral infection causing ear pain, pressure, sometimes fever.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Ibuprofen (Advil)",
                "purpose": "Reduces pain and inflammation",
                "dosage": "200-400mg every 4-6 hours",
                "duration": "Until pain resolves",
                "warnings": "Take with food."
            },
            {
                "name": "Ear Drops (Antipyrine-Benzocaine)",
                "purpose": "Numbs ear pain",
                "dosage": "3-4 drops in affected ear every 1-2 hours",
                "duration": "Up to 4 days",
                "warnings": "Don't use if eardrum is perforated."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Warm Compress",
                "instructions": "Apply warm, moist cloth to affected ear for 10-15 minutes",
                "effectiveness": "Relieves pain and pressure",
                "precautions": "Not too hot"
            }
        ],
        "tests": [
            {"test": "Otoscopic Examination", "reason": "Confirm diagnosis", "urgency": "urgent"}
        ],
        "specialists": ["ENT Specialist", "General Physician"],
        "emergency_level": "moderate",
        "critical_flags": [
            "See doctor if: severe pain, fever, drainage from ear, symptoms last >2 days"
        ]
    },
    
    "pink eye": {
        "conditions": [
            {
                "condition": "Conjunctivitis (Pink Eye)",
                "confidence": 75,
                "description": "Inflammation of eye causing redness, discharge, itching. Can be viral or bacterial.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Artificial Tears",
                "purpose": "Soothes irritation and flushes eye",
                "dosage": "1-2 drops every 2-4 hours",
                "duration": "As needed",
                "warnings": "Use preservative-free if using frequently."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Warm Compress",
                "instructions": "Apply clean, warm, damp cloth to closed eye for 5-10 minutes",
                "effectiveness": "Relieves discomfort and removes discharge",
                "precautions": "Use separate cloth for each eye. Wash hands frequently."
            },
            {
                "remedy": "Avoid Contact Lenses",
                "instructions": "Don't wear contacts until infection clears",
                "effectiveness": "Prevents worsening and spread",
                "precautions": "Discard current lenses and case"
            }
        ],
        "tests": [],
        "specialists": ["Ophthalmologist", "Optometrist"],
        "emergency_level": "normal",
        "critical_flags": [
            "See doctor if: vision changes, severe pain, light sensitivity, symptoms worsen or last >7 days"
        ]
    },
    
    "sinus infection": {
        "conditions": [
            {
                "condition": "Sinusitis",
                "confidence": 70,
                "description": "Inflammation of sinuses causing facial pressure, nasal congestion, thick discharge.",
                "severity": "moderate"
            }
        ],
        "medications": [
            {
                "name": "Pseudoephedrine (Sudafed)",
                "purpose": "Reduces sinus congestion",
                "dosage": "30-60mg every 4-6 hours",
                "duration": "Up to 7 days",
                "warnings": "Not for high blood pressure or heart disease."
            },
            {
                "name": "Nasal Saline Spray",
                "purpose": "Moisturizes and flushes sinuses",
                "dosage": "2-3 sprays per nostril several times daily",
                "duration": "As needed",
                "warnings": "Safe for long-term use."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Steam Inhalation",
                "instructions": "Breathe steam from hot water for 10-15 minutes, 2-3 times daily",
                "effectiveness": "Loosens mucus and relieves pressure",
                "precautions": "Be careful not to burn yourself"
            },
            {
                "remedy": "Neti Pot",
                "instructions": "Rinse sinuses with saline solution using neti pot",
                "effectiveness": "Flushes out mucus and allergens",
                "precautions": "Use distilled or boiled water only"
            }
        ],
        "tests": [
            {"test": "CT Scan of Sinuses", "reason": "If chronic or recurrent", "urgency": "routine"}
        ],
        "specialists": ["ENT Specialist"],
        "emergency_level": "normal"
    },
    
    "acid reflux": {
        "conditions": [
            {
                "condition": "GERD (Gastroesophageal Reflux Disease)",
                "confidence": 70,
                "description": "Stomach acid flowing back into esophagus causing heartburn, sour taste.",
                "severity": "mild"
            }
        ],
        "medications": [
            {
                "name": "Omeprazole (Prilosec OTC)",
                "purpose": "Reduces stomach acid production",
                "dosage": "20mg once daily before breakfast",
                "duration": "14 days, may repeat every 4 months",
                "warnings": "Take 30-60 minutes before eating. See doctor if no improvement."
            },
            {
                "name": "Calcium Carbonate (Tums)",
                "purpose": "Neutralizes stomach acid quickly",
                "dosage": "2-4 tablets as needed",
                "duration": "As needed",
                "warnings": "Don't exceed 7 tablets in 24 hours."
            }
        ],
        "home_remedies": [
            {
                "remedy": "Elevate Head of Bed",
                "instructions": "Raise head of bed 6-8 inches or use wedge pillow",
                "effectiveness": "Prevents acid from flowing back up at night",
                "precautions": "Don't just use extra pillows (can worsen symptoms)"
            },
            {
                "remedy": "Avoid Trigger Foods",
                "instructions": "Avoid spicy, fatty, acidic foods, chocolate, caffeine, alcohol",
                "effectiveness": "Reduces acid production and reflux",
                "precautions": "Keep food diary to identify personal triggers"
            },
            {
                "remedy": "Don't Eat Before Bed",
                "instructions": "Finish eating 3 hours before lying down",
                "effectiveness": "Allows stomach to empty before sleep",
                "precautions": "None"
            }
        ],
        "tests": [
            {"test": "Endoscopy", "reason": "If symptoms persist despite treatment", "urgency": "routine"}
        ],
        "specialists": ["Gastroenterologist"],
        "emergency_level": "normal"
    },
    
    # ========== EMERGENCY CONDITIONS (kept from original) ==========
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
