# 🌉 ConceptBridge
### GATE EE Companion — AI that teaches the *why*, not just the *what*

> *"Every AI gives you the formula. ConceptBridge explains why the formula exists."*

---

## 🎯 The Problem

**150,000+ students appear for GATE EE every year. Most fail — not because they're lazy, but because no tool teaches EE the right way.**

As a 2nd year EE student, I lived this problem every single day:

- 📚 **Too many books** — Ravish Singh, SK Bhattacharya, Sadiku, Van Valkenburg... which one? Which chapter?
- 🤖 **AI gives wrong answers** — GPT and others hallucinate on circuit analysis, give wrong methods for network synthesis
- 💨 **Context resets every chat** — You explain your background, it forgets. New chat, start over. Every. Single. Time.
- 🧩 **Nobody teaches connections** — GATE tests how concepts *connect*, not just individual topics. Laplace → Transfer Functions → Control Systems → Power Systems. No tool maps this.
- 😰 **No intuition, only formulas** — Teachers dump equations. Nobody explains *why* ABCD parameters exist, *what* Poynting Vector physically means, *why* Cauer Form uses continued fractions.

**ConceptBridge fixes all of this.**

---

## 💡 What is ConceptBridge?

ConceptBridge is an AI agent that teaches GATE EE concepts the way **HC Verma, 3Blue1Brown, and Tapas Bhattacharya** would — with deep physical intuition, complete derivations, and zero skipped steps.

### It does what no other tool does:

| Feature | GPT/Other AI | ConceptBridge |
|---|---|---|
| Teaches with physical intuition first | ❌ | ✅ |
| Remembers your progress across sessions | ❌ | ✅ MongoDB |
| Checks prerequisites before teaching | ❌ | ✅ |
| Searches YOUR actual books | ❌ | ✅ RAG |
| Tests retention after 7 days | ❌ | ✅ |
| Maps concept dependencies | ❌ | ✅ |
| Feynman technique built-in | ❌ | ✅ |

---

## 🧠 How It Teaches

Every concept follows this exact flow:

```
1. WHY does this concept exist? (real-world motivation)
2. INTUITION — analogy, physical picture, no equations yet
3. MATHEMATICS — full derivation, zero steps skipped  
4. CONNECTIONS — what does this lead to?
5. GATE PYQ — previous year question with full solution
6. FEYNMAN TEST — you explain it back, agent finds your gap
7. 7-DAY REVIEW — comes back to test if it actually stuck
```

### Example — Poynting Vector:
> *"Energy doesn't flow through the wire — it flows through the SPACE around it. S = E × H tells you exactly where and how fast. In a coaxial cable, look at the direction of E (radial), direction of H (circular) — their cross product points ALONG the cable. That's where the energy is going."*
>
> — ConceptBridge, citing Sadiku Chapter 10

---

## 🏗️ Architecture

```
Student Query
     ↓
FastAPI Backend
     ↓
┌─────────────────────────────────┐
│  Concept Dependency Graph       │  ← checks prerequisites
│  (concepts.py)                  │
└─────────────────────────────────┘
     ↓
┌─────────────────────────────────┐
│  RAG — Deep Book Search         │  ← searches YOUR books
│  Ravish Singh + SK Bhattacharya │
│  + Sadiku (ChromaDB)            │
└─────────────────────────────────┘
     ↓
┌─────────────────────────────────┐
│  Gemini 2.0 Flash               │  ← teaching brain
│  (Google Cloud)                 │
└─────────────────────────────────┘
     ↓
┌─────────────────────────────────┐
│  MongoDB Atlas MCP              │  ← persistent memory
│  Progress + Sessions + Reviews  │
└─────────────────────────────────┘
     ↓
Beautiful Dark UI (index.html)
```

---

## ⚡ Tech Stack

| Component | Technology |
|---|---|
| AI Brain | **Gemini 2.0 Flash** (Google Cloud) |
| Memory & Storage | **MongoDB Atlas** (MCP Partner) |
| RAG / Book Search | **ChromaDB + HuggingFace Embeddings** |
| Backend | **FastAPI + Python** |
| Frontend | **Vanilla HTML/CSS/JS** |
| Books Indexed | Ravish Singh, SK Bhattacharya, Sadiku |

---

## 🎓 GATE EE Topics Covered

```
Network Theory          ████████████  Very High weightage
Two-port Networks       ████████████  Very High weightage  
Laplace Transform       ████████████  Very High weightage
ABCD / Z / Y / H / G   ████████████  Very High weightage
Network Synthesis       █████████     High weightage
Cauer Form              ████████████  Very High weightage
Foster Form             █████████     High weightage
EMFT                    ████████████  Very High weightage
Maxwell Equations       ████████████  Very High weightage
Transmission Lines      ████████████  Very High weightage
Poynting Vector         █████████     High weightage
Basic Electronics       ████████████  Very High weightage
```

---

## 🚀 Setup & Run

### Prerequisites
- Python 3.10+
- MongoDB Atlas account (free tier)
- Gemini API key (Google AI Studio)

### Installation

```bash
# Clone the repo
git clone https://github.com/jyotikdeep10-cyber/conceptbridgee
cd conceptbridgee

# Install dependencies
pip install -r requirements.txt

# Create .env file
GEMINI_API_KEY=your_gemini_key
GROQ_API_KEY=your_groq_key  
MONGO_URI=your_mongodb_uri

# Index your books (place PDFs in books/ folder)
python rag.py

# Run the server
python -m uvicorn app:app --reload
```

### Open in browser
```
http://localhost:8000
```

---

## 📁 Project Structure

```
conceptbridgee/
├── app.py              # FastAPI backend
├── concepts.py         # GATE EE dependency graph
├── memory.py           # MongoDB session management
├── prompt.py           # ConceptBridge teaching brain
├── rag.py              # Book search (RAG)
├── teacher.py          # CLI agent
├── index.html          # Web UI
├── books/              # Your EE PDFs (not committed)
│   ├── ravish_singh.pdf
│   ├── sk_bhattacharya.pdf
│   └── sadiku.pdf
└── requirements.txt
```

---

## 🏆 Why This Wins

**The builder IS the user.**

I'm a 2nd year EE student heading into GATE preparation. I built the tool I desperately needed. Every concept in this app — ABCD parameters, Cauer Form, Transmission Lines, Poynting Vector — is something that genuinely confused me. ConceptBridge teaches them the way I wish someone had taught me.

**150,000 students appear for GATE EE every year.**  
Most have the same confusion. Same books. Same gaps.  
ConceptBridge is built for every single one of them.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) file.

---

## 🙏 Built with

- Google Cloud + Gemini 2.0
- MongoDB Atlas MCP
- ChromaDB
- FastAPI
- 2 years of EE frustration turned into code ⚡
