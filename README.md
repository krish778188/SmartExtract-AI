# SmartExtract AI 📄

An AI-powered Automated Document Insights Platform that converts unstructured PDF documents (like invoices) into actionable, machine-readable JSON schemas. 

This project solves the "messy data" bottleneck by leveraging **LangChain** and **Google Gemini** to extract precise data points and enforce strict output structures using **Pydantic**. 

## 🚀 Features

*   **Intelligent Data Extraction:** Converts raw PDF text into cleanly structured data.
*   **Strict Schema Enforcement:** Uses LangChain's `with_structured_output()` and Pydantic to guarantee zero formatting hallucinations and perfectly nested JSON.
*   **Streamlit Dashboard:** A clean, production-ready web interface for easy document uploading and data visualization.
*   **Cost-Efficient & Fast:** Powered by Google's `gemini-1.5-flash` model.

## 🛠️ Tech Stack

*   **UI / Frontend:** Streamlit
*   **AI Orchestration:** LangChain
*   **LLM Provider:** Google Gemini API (`langchain-google-genai`)
*   **Data Validation:** Pydantic
*   **PDF Parsing:** PyPDF2
*   **Environment Management:** python-dotenv

## ⚙️ Local Setup & Installation

**1. Clone the repository**
```bash
git clone [https://github.com/krish778188/SmartExtract-AI.git](https://github.com/krish778188/SmartExtract-AI.git)
cd SmartExtract-AI
