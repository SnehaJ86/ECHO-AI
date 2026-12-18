# ECHO AI
### Evidence-Based Claim Verification and Hallucination Detection System

ECHO AI is an AI-powered claim verification system designed to identify misleading, unsupported, and potentially false information using Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and real-time evidence retrieval.

The system analyzes user-provided content, extracts individual claims, retrieves relevant evidence from online sources, and evaluates the claims to generate evidence-based verification reports.

## Project Overview

With the rapid growth of online information, distinguishing reliable information from misleading or fabricated content has become increasingly difficult.

ECHO AI addresses this challenge by combining LLM-based reasoning with external evidence retrieval to provide transparent and explainable claim verification.

## Key Features

- **Multi-format Input:** Accepts text, PDF documents, and URLs.
- **Claim Extraction:** Identifies individual factual claims from submitted content.
- **Evidence Retrieval:** Searches for relevant information from online sources.
- **AI-Powered Verification:** Uses LLM-based analysis to evaluate extracted claims.
- **Verdict Classification:** Categorizes claims into:
  - Supported
  - Refuted
  - Mixed
  - Insufficient Evidence
- **Explainable Results:** Provides explanations and supporting evidence for individual claims.
- **Source References:** Displays relevant evidence links.
- **Interactive Dashboard:** Streamlit-based interface for submitting content and viewing verification reports.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Groq API |
| LLM Framework | LangChain |
| Agent Workflow | LangGraph |
| Information Retrieval | Tavily API |
| AI Concepts | NLP, RAG, LLMs |
| Data Processing | Python Libraries |

## System Workflow

1. User submits text, a PDF, or a URL.
2. The system extracts the content.
3. The LLM identifies individual factual claims.
4. Relevant evidence is retrieved using online search.
5. Retrieved evidence is analyzed against each claim.
6. The verification system generates a verdict.
7. Results are presented through an interactive dashboard with explanations and source references.

## Project Architecture

```text
ECHO-AI/
│
├── app.py
├── echo_core.py
├── evidence_search.py
├── verifier.py
├── vector_store.py
├── requirements.txt
│
├── README.md
├── .gitignore
│
└── assets/
```

*Note: Update this structure to match your actual project files.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SnehaJ86/ECHO-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd ECHO-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Keys

Create a `.env` file in the project directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your actual API keys to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## Future Enhancements

- Multi-agent collaboration for independent claim investigation.
- Advanced hallucination detection and evidence validation.
- Improved source credibility assessment.
- Confidence scoring and verification analytics.
- Enhanced document analysis.
- Advanced reporting and downloadable verification reports.

## Project Objective

The primary objective of ECHO AI is to improve information reliability by combining artificial intelligence, evidence retrieval, and explainable verification into a unified application.

## Author

**Sneha Joby**

GitHub: https://github.com/SnehaJ86

LinkedIn: https://www.linkedin.com/in/sneha-joby-aa9ab0353/

---

*ECHO AI – Verify Information. Discover Evidence. Build Trust.*