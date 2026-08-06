import os
import streamlit as st
import PyPDF2
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# 1. Define the Pydantic Schema
class Invoice(BaseModel):
    invoice_number: str
    invoice_date: str
    total_amount: float
    vendor_name: str
    vendor_address: str
    customer_name: str
    customer_address: str
    items: List[dict]
    notes: Optional[str] = None

# 2. Set up the Streamlit Interface
st.set_page_config(page_title="SmartExtract AI", layout="centered")
st.title("SmartExtract AI 📄")
st.write("Upload a PDF invoice to automatically extract its structured data.")

# Create the file uploader widget
uploaded_file = st.file_uploader("Upload Invoice (PDF)", type=["pdf"])

if uploaded_file is not None:
    # Read the PDF from Streamlit's memory buffer
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    raw_text = ""
    
    # Iterate through pages and extract text
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            raw_text += extracted + "\n"
    if not raw_text.strip():
        st.error("🚨 No text could be extracted from this PDF. If this is a scanned image, standard PDF readers cannot read it.")
        st.stop() # This halts the script so it doesn't waste an API call
    # --------------------------------- 
    # Optional: Let the user view the raw text before extracting
    with st.expander("View Raw Extracted Text"):
        st.text(raw_text)

    # 3. LangChain Execution Block
    # 3. LangChain Execution Block
    # 3. LangChain Execution Block
    if st.button("Extract Data"):
        
        # Guardrail: Ensure text actually exists before calling the API
        if not raw_text.strip():
            st.error("🚨 No text could be extracted. Please ensure the PDF is text-based and not a scanned image.")
            st.stop()
            
        with st.spinner("Processing document with Gemini..."):
            try:
                # 1. Simplify the Prompt Template
                prompt = ChatPromptTemplate.from_messages([
                    SystemMessage(content="You are an AI data extractor. Extract the invoice data from the text strictly according to the required schema. If a field is not present, return 'Not Found' or 0 for numbers."),
                    HumanMessage(content="{invoice_data}"),
                ])

                # 2. Initialize Model
                model = ChatGoogleGenerativeAI(
                    model="gemini-3.6-flash",  
                    temperature=0.0,
                    max_retries=2,
                )
                
                # 3. THE FIX: Bind the Pydantic schema natively to the model
                structured_model = model.with_structured_output(Invoice)
                
                # 4. Create the new, simplified LCEL chain
                chain = prompt | structured_model
                
                # 5. Invoke the chain (it automatically returns your Pydantic Invoice object!)
                parsed_invoice = chain.invoke({
                    "invoice_data": raw_text
                })
                
                # Display the structured data
                st.success("Extraction Complete!")
                st.json(parsed_invoice.model_dump())
                
            except Exception as e:
                st.error(f"An error occurred: {e}")