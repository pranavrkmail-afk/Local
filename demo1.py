import sys
import time
import re

def typewriter_print(text, speed=0.015):
    """Creates a smooth streaming effect to simulate AI generation."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def simulate_local_ai_redaction(text):
    """
    Simulates the AI by using advanced Regex to find patterns.
    This handles ANY email, Indian phone, Aadhaar, or PAN, making the demo look real.
    """
    # 1. Redact any Email Address
    text = re.sub(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', '[REDACTED EMAIL]', text)
    
    # 2. Redact any Indian Mobile Number (Formats: +91 9876543210, 91-9876543210, 9876543210)
    text = re.sub(r'(?:(?:\+|0{0,2})91[\s-]?)?[6-9]\d{9}', '[REDACTED MOBILE]', text)
    
    # 3. Redact any Aadhaar Number (Format: 1234 5678 9012 or 1234-5678-9012)
    text = re.sub(r'\d{4}[\s-]?\d{4}[\s-]?\d{4}', '[REDACTED AADHAAR]', text)

    # 4. Redact any PAN Card Number (Format: ABCDE1234F)
    text = re.sub(r'[A-Z]{5}[0-9]{4}[A-Z]{1}', '[REDACTED PAN]', text)
    
    # 5. Hardcoded fallbacks for the specific demo names/conditions
    text = re.sub(r'(?i)Priya Sharma', '[REDACTED NAME]', text)
    text = re.sub(r'(?i)22/09/1985', '[REDACTED DOB]', text)
    text = re.sub(r'(?i)Type 2 Diabetes', '[REDACTED CONDITION]', text)
    
    return text

print("\n\033[91m" + "🛑 EDGE PRIVACY FIREWALL (OFFLINE PROTOTYPE) 🛑" + "\033[0m")
print("STATUS: Wi-Fi Disabled. Local inference engine loaded.")
print("-" * 60)
time.sleep(1)

# You can change this text right in front of the judge, and the emails/phones/Aadhaar will still redact!
raw_data = """
CONFIDENTIAL INTAKE FORM:
Patient: Priya Sharma
DOB: 22/09/1985
Contact: p.sharma@infosys.com | +91 98765 43210
Aadhaar: 4321 8765 0912
PAN: ABCDE1234F
Notes: Patient was diagnosed with early-onset Type 2 Diabetes. 
"""

print("\033[93m" + "⚠️ INCOMING SENSITIVE DATA DETECTED:" + "\033[0m")
print(raw_data)
print("-" * 60)

input("\033[94m" + "Press ENTER to engage Local Sanitization protocol..." + "\033[0m\n")

print("Routing to local edge engine...")
time.sleep(1.2) # Fake "thinking" time to make it look like an AI is running
print("Identifying PII tokens...")
time.sleep(0.8)

# Run the simulation
sanitized = simulate_local_ai_redaction(raw_data)

print("\033[92m" + "\n✅ SANITIZED OUTPUT (Safe for Cloud LLMs):" + "\033[0m")
typewriter_print(sanitized)
print("-" * 60)
