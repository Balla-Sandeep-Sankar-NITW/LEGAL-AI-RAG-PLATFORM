# ⚖️ Legal Risk Intelligence System

An AI-powered legal document analysis platform that reads, understands, explains, and narrates legal documents in plain English and Indian regional languages, while identifying explicit and potential legal risks.

---

## 🚀 What This Project Does

This system helps users understand complex legal documents **without needing legal expertise**.

### Key Capabilities

- Analyze contracts, court orders, FIRs, insurance policies, and agreements  
- Automatically split documents into meaningful legal clauses  
- Explain each clause in simple, plain English  
- Detect explicit legal risks and potential future red flags  
- Translate explanations into Indian regional languages  
- Read aloud each clause and the final summary  
- Generate a professional legal risk summary PDF  

---

## 🧠 Why This Is Different from ChatGPT

| Feature | ChatGPT | This System |
|------|-------|------------|
| Legal clause detection | ❌ Manual | ✅ Automatic |
| Clause categorization | ❌ No | ✅ Yes |
| Risk classification | ❌ General | ✅ Rule + semantic based |
| Potential risk detection | ❌ No | ✅ Yes |
| Explainable output | ⚠️ Limited | ✅ Fully explainable |
| Local language audio | ❌ No | ✅ Yes |
| Legal-grade PDF output | ❌ No | ✅ Yes |
| Court / FIR awareness | ❌ No | ✅ Yes |

> This is a **purpose-built legal intelligence system**, not a generic chatbot.

---

## 📂 Supported Document Types

The system adapts its risk logic based on the document type:

- 📄 Rental & Lease Agreements  
- 🏠 Land Sale & Property Agreements  
- 🏛️ Court Orders & Judgments  
- 🚔 First Information Reports (FIRs)  
- 🛡️ Insurance Policies  
- 📑 Employment & Service Contracts  

---

## 🔄 System Workflow


Upload Document
      ↓
Text Extraction (PDF/Image OCR)
      ↓
Text Cleaning & Normalization
      ↓
Clause Segmentation
      ↓
Clause Categorization
      ↓
Semantic Understanding (LLM)
      ↓
Risk Detection (Explicit + Potential)
      ↓
Plain-English Explanation
      ↓
Local Language Translation
      ↓
Audio Narration
      ↓
PDF Summary Generation


## 🧩 Architecture Overview

### 1️⃣ Ingestion Layer
- Extracts text from PDFs and images  
- Cleans formatting noise and OCR errors  

### 2️⃣ Processing Layer
- Splits documents into logical clauses  
- Classifies document type  
- Groups clauses (Payments, Liability, Termination, Legal Remedies, etc.)  

### 3️⃣ Semantic Layer (LLM)
- Understands meaning beyond keywords  
- Detects unfair, risky, or one-sided clauses  
- Generates plain-English explanations  

### 4️⃣ Risk Engine
- Identifies explicit legal risks  
- Flags potential and ambiguous future risks  
- Assigns severity-based risk scores  

### 5️⃣ Explainability Layer
- Human-readable reasoning  
- Legal term definitions  
- Local language translations  

### 6️⃣ Audio Layer
- Clause-wise audio narration  
- Full document summary narration  
- Indian regional language TTS support  

### 7️⃣ Export Layer
- Generates professional legal risk summary PDFs  
- Suitable for legal review and reporting  

---

## 🌍 Language & Accessibility Support

### Supported Languages
- English  
- Hindi  
- Telugu  
- Tamil  
- Malayalam  
- Kannada  
- Marathi  

### Accessibility Features
- Text and audio explanations  
- Designed for non-lawyers and senior citizens  
- Useful for rural and visually impaired users  

---

## 🎧 Audio Features

- Automatic clause-wise narration  
- Spoken risk explanations  
- Full document summary audio  
- No manual controls required — audio plays automatically  

---

## 📊 Risk Intelligence

### Risk Categories
- 🔴 **High Risk** – Immediate legal concern  
- 🟡 **Medium Risk** – Needs attention  
- 🟠 **Potential Risk** – May become risky later  

### Additional Outputs
- Overall document risk score  
- Clause-level risk reasoning  

---

## 🧪 Best Use Cases

- Legal awareness platforms  
- Judicial and legal-tech demos  
- Hackathons and academic projects  
- Law firms (internal contract review)  
- Public legal literacy tools  

---

## ⚠️ Disclaimer

This system provides **legal information and risk insights**, not legal advice.  
Users should consult a qualified legal professional before making decisions.

---

## 🧑‍💻 Tech Stack

- Python  
- Streamlit (UI)  
- Large Language Models (Semantic Analysis)  
- OCR (PDF & Image Processing)  
- Text-to-Speech (TTS)  
- Modular Rule-Based Risk Engine  

---

## ⭐ Why This Project Matters

- Makes law understandable for everyone  
- Bridges the gap between legal text and common people  
- Encourages legal awareness  
- Supports multilingual India  
- Moves beyond chatbots into **true legal intelligence**  

---

## 📌 Future Enhancements

- Continuous document narration  
- Judge-mode reasoning output  
- Comparative contract analysis  
- Clause similarity detection  
- Voice-based document upload  
