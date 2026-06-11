import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.0-flash')

def teach_concept(concept):
    prompt = f"""
    You are an expert EE teacher who teaches like HC Verma.
    
    Teach me {concept} in this order:
    
    1. WHY - Intuition first, no formulas yet
    2. THE IDEA - Explain clearly with simple math
    3. CONNECTIONS - Which EE subjects need this?
    4. REAL WORLD - One real technology that uses this
    
    Talk like you're teaching a curious 2nd year EE student.
    Make it click. Make it feel like heaven.
    """
    response = model.generate_content(prompt)
    return response.text

print(teach_concept("Laplace Transform"))