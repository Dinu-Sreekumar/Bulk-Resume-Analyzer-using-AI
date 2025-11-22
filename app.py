import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from typing import List, Optional

# Load environment variables
load_dotenv()

# Configure Streamlit page settings
st.set_page_config(
    page_title="Bulk Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# --- Pydantic Model for Structured Output ---
class ResumeData(BaseModel):
    name: str = Field(..., description="Full name of the candidate")
    overview: str = Field(..., description="Brief professional summary or objective")
    links: List[str] = Field(default=[], description="List of professional links (GitHub, LinkedIn, Portfolio, etc.)")
    email: Optional[str] = Field(None, description="Email address of the candidate")
    phone_number: Optional[str] = Field(None, description="Contact phone number")
    years_of_experience: Optional[str] = Field(None, description="Estimated total years of professional experience (e.g., '5 years', 'Fresh Graduate')")
    highest_education: Optional[str] = Field(None, description="Highest degree or qualification obtained")
    certifications: List[str] = Field(default=[], description="List of recognized certifications")
    current_location: Optional[str] = Field(None, description="Current city/country of the candidate")
    technical_skills: List[str] = Field(default=[], description="List of technical skills")
    soft_skills: List[str] = Field(default=[], description="List of soft/interpersonal skills")
    projects: List[str] = Field(default=[], description="List of key projects mentioned")
    other_important_info: str = Field(..., description="Any other notable achievements, certifications, or details")
    ai_summary: str = Field(..., description="Inferred insights about the candidate, potential roles they could fill, and strengths not explicitly stated.")

# --- Main Application ---
def main():
    st.title("📄 Bulk Resume Analyzer")
    st.markdown("Upload multiple PDF resumes to extract key information using **Gemini 2.5 Flash**.")

    # Sidebar for API Key (optional override) or status
    with st.sidebar:
        st.header("Configuration")
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            api_key = st.text_input("Enter Gemini API Key", type="password")
            if not api_key:
                st.warning("Please provide an API Key in .env or here.")
                st.stop()
        else:
            st.success("API Key loaded from .env")

    # File Uploader
    uploaded_files = st.file_uploader(
        "Upload PDF Resumes", 
        type=["pdf"], 
        accept_multiple_files=True
    )

    if uploaded_files:
        if st.button(f"Analyze {len(uploaded_files)} Resumes"):
            
            # Initialize Gemini Client
            client = genai.Client(api_key=api_key)
            
            results = []
            progress_bar = st.progress(0)
            status_text = st.empty()

            for i, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"Processing: {uploaded_file.name}...")
                
                try:
                    # Read PDF bytes
                    pdf_bytes = uploaded_file.getvalue()
                    
                    # Prompt for the model
                    prompt = """
                    Analyze the attached resume and extract the following information in strict JSON format:
                    - Name
                    - Overview
                    - Links (GitHub, LinkedIn, Portfolio or any other relevant links)
                    - Email
                    - Phone Number
                    - Years of Experience (Estimate based on work history)
                    - Highest Education
                    - Certifications
                    - Current Location
                    - Technical Skills
                    - Soft Skills
                    - Projects
                    - Other Important Things
                    - AI Summary: Infer insights about the candidate. What roles could they fill? What are their hidden strengths? Provide a professional summary based on your analysis, not just what is explicitly written.
                    """

                    # Call Gemini API
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=[
                            types.Content(
                                parts=[
                                    types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
                                    types.Part.from_text(text=prompt)
                                ]
                            )
                        ],
                        config=types.GenerateContentConfig(
                            response_mime_type="application/json",
                            response_schema=ResumeData
                        )
                    )

                    # Parse response
                    if response.parsed:
                        data = response.parsed.model_dump()
                        data['filename'] = uploaded_file.name # Add filename to result
                        results.append(data)
                    else:
                        st.error(f"Failed to parse response for {uploaded_file.name}")

                except Exception as e:
                    st.error(f"Error processing {uploaded_file.name}: {str(e)}")
                
                # Update progress
                progress_bar.progress((i + 1) / len(uploaded_files))

            status_text.text("Analysis Complete!")
            
            # Display Results
            if results:
                df = pd.DataFrame(results)
                
                # Reorder columns to put filename first
                cols = ['filename'] + [c for c in df.columns if c != 'filename']
                df = df[cols]

                st.subheader("Analysis Results")
                st.dataframe(df, use_container_width=True)

                # CSV Download
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Download Results as CSV",
                    data=csv,
                    file_name="resume_analysis.csv",
                    mime="text/csv",
                )
            else:
                st.warning("No data extracted.")

if __name__ == "__main__":
    main()
