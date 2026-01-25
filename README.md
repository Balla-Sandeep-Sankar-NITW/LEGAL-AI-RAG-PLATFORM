⚖️ Legal Risk Intelligence System

An AI-powered legal document analysis platform that reads, understands, explains, and narrates legal documents in plain English and Indian regional languages, while identifying explicit and potential legal risks.

🚀 What This Project Does

This system helps users understand complex legal documents without needing legal expertise.

It can:

Analyze contracts, court orders, FIRs, insurance policies, and agreements

Split documents into meaningful clauses

Explain each clause in simple language

Detect legal risks and potential red flags

Translate explanations into Indian regional languages

Read aloud each clause and the final summary

Generate a professional legal risk summary PDF

🧠 Why This Is Different from ChatGPT
Feature	ChatGPT	This System
Legal clause detection	❌ Manual	✅ Automatic
Clause categorization	❌ No	✅ Yes
Risk classification	❌ General	✅ Rule + semantic based
Potential risk detection	❌ No	✅ Yes
Explainable output	⚠️ Limited	✅ Fully explainable
Local language audio	❌ No	✅ Yes
Legal-grade PDF output	❌ No	✅ Yes
Court / FIR awareness	❌ No	✅ Yes

This is a purpose-built legal intelligence system — not a generic chatbot.

📂 Supported Document Types

The system adapts its risk logic based on document type:

📄 Rental & Lease Agreements

🏠 Land Sale & Property Agreements

🏛️ Court Orders & Judgments

🚔 First Information Reports (FIRs)

🛡️ Insurance Policies

📑 Employment & Service Contracts

🔄 How the System Works (Workflow)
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

🧩 Architecture Overview
1️⃣ Ingestion

Extracts text from PDFs and images

Cleans formatting, noise, and OCR errors

2️⃣ Processing Layer

Splits documents into logical clauses

Classifies document type

Groups clauses (Payments, Liability, Termination, Legal Remedies, etc.)

3️⃣ Semantic Layer (LLM)

Understands meaning, not just keywords

Detects unfair, risky, or one-sided language

Explains clauses in plain English

4️⃣ Risk Engine

Explicit risks (clearly dangerous clauses)

Potential risks (ambiguous or future-impact clauses)

Severity-based scoring

5️⃣ Explainability Layer

Human-readable explanations

Legal term definitions

Local language translations

6️⃣ Audio Layer

Auto-generated narration per clause

Overall document audio summary

Supports Indian regional languages

7️⃣ Export Layer

Generates professional legal risk summary PDF

Suitable for legal review & reporting

🌍 Language & Accessibility Support

English

Hindi

Telugu

Tamil

Malayalam

Kannada

Marathi

Includes both text and audio narration, making it accessible for:

Non-lawyers

Senior citizens

Rural users

Visually impaired users

🎧 Audio Features

Clause-wise narration (automatic)

Risk explanation spoken aloud

Full document summary narration

Local language speech synthesis

No buttons required — audio appears automatically.

📊 Risk Intelligence

The system identifies:

🔴 High Risk – Immediate legal concern

🟡 Medium Risk – Needs attention

🟠 Potential Risk – May become risky later

Also computes:

Overall Risk Score

Clause-level risk reasoning

🧪 Best Use Cases

Legal awareness platforms

Judicial & legal tech demos

Hackathons & academic projects

Law firms (internal review)

Public legal literacy tools

⚠️ Disclaimer

This system provides legal information and risk insights, not legal advice.
Users should consult a qualified legal professional for final decisions.

🧑‍💻 Tech Stack

Python

Streamlit (UI)

LLM / Semantic Analysis

OCR (PDF & Image)

Text-to-Speech (TTS)

Modular Rule-Based Risk Engine

⭐ Why This Project Matters

Makes law understandable

Bridges gap between legal text and common people

Encourages legal awareness

Supports multilingual India

Goes beyond chatbots into true legal intelligence

📌 Future Enhancements

Continuous document narration

Judge-mode reasoning output

Comparative contract analysis

Clause similarity detection

Voice-based document upload