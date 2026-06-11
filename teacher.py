from groq import Groq
from dotenv import load_dotenv
from memory import save_study_session, get_my_progress
from concepts import get_study_order
from prompt import SYSTEM_PROMPT
from rag import search_books
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_conceptbridge(question, history=[]):
    # Step 1: RAG se relevant content nikalo
    print("\n📖 Searching your books...")
    results = search_books(question, k=3)
    
    book_context = ""
    for r in results:
        book_name = r.metadata['book'].replace('_', ' ').title()
        book_context += f"\n[From {book_name}]:\n{r.page_content}\n"
    
    # Step 2: Context ke saath Groq ko bhejo
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": f"Reference material from student's books:\n{book_context}"},
    ]
    messages.extend(history)
    messages.append({"role": "user", "content": question})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=2048
    )
    return response.choices[0].message.content

def study_topic(topic):
    order = get_study_order(topic)
    
    if len(order) > 1:
        print(f"\n📚 ConceptBridge says:")
        print(f"To understand '{topic}', you need:")
        for i, t in enumerate(order[:-1], 1):
            print(f"  {i}. {t}")
        print(f"  ✅ Then: {topic}\n")
    
    print(f"\n🎯 Starting: {topic}\n")
    print("-" * 50)
    
    response = ask_conceptbridge(
        f"Teach me '{topic}' in your ConceptBridge style. Start with physical intuition, then math, then give me a GATE PYQ."
    )
    print(response)
    print("-" * 50)
    
    print("\n💡 FEYNMAN TEST:")
    user_explanation = input("Ab tum explain karo mujhe (junior student hoon main): ")
    
    feedback = ask_conceptbridge(f"Student explained '{topic}' like this: '{user_explanation}'. Find the exact gap and fix only the root cause. Be encouraging, say what is right first.")
    print("\n🔍 ConceptBridge Feedback:")
    print(feedback)
    
    understood = input("\nKya concept clear hua? (y/n): ")
    gaps = input("Kya gaps rahi? (short mein likho): ")
    
    save_study_session(topic, understood == 'y', [gaps])
    print("\n✅ Session saved to MongoDB!")
    print("7 din baad ConceptBridge tumhe test karega! 🎯")

if __name__ == "__main__":
    print("=" * 50)
    print("🌉 Welcome to ConceptBridge!")
    print("GATE EE ka sabse deep teacher")
    print("=" * 50)
    
    print("\nKonsa topic samajhna hai?")
    print("1. ABCD Parameters")
    print("2. Cauer Form")
    print("3. Transmission Lines")
    print("4. Poynting Vector")
    print("5. Custom topic")
    
    choice = input("\nChoice (1-5): ")
    
    topics = {
        "1": "ABCD Parameters",
        "2": "Cauer Form",
        "3": "Transmission Lines",
        "4": "Poynting Vector",
    }
    
    if choice in topics:
        study_topic(topics[choice])
    else:
        topic = input("Topic name likho: ")
        study_topic(topic)