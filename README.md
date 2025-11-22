# Gemini Resume Analyzer

![Bulk Resume Analyzer UI](ui_screenshot.png)

A high-speed bulk resume analyzer built with **Streamlit** and **Google Gemini 2.5 Flash**. This tool allows you to upload multiple PDF resumes, extract structured data (Skills, Experience, Education, Contact Info), and get AI-driven insights and summaries for each candidate.

## Features

-   **Bulk PDF Processing**: Upload multiple resumes at once.
-   **AI-Powered Extraction**: Uses Google's Gemini 2.5 Flash model for fast and accurate data extraction.
-   **Structured Data**: Automatically extracts:
    -   Name, Email, Phone Number
    -   Years of Experience
    -   Highest Education
    -   Skills (Technical & Soft)
    -   Projects & Certifications
-   **AI Summary**: Generates a professional summary and infers potential roles and hidden strengths.
-   **Export to CSV**: Download the analysis results for further processing.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/Gemini-Resume-Analyzer.git
    cd Gemini-Resume-Analyzer
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Key**:
    -   Create a `.env` file in the root directory.
    -   Add your Google Gemini API key:
        ```env
        GEMINI_API_KEY=your_api_key_here
        ```

## Usage

1.  Run the Streamlit app:
    ```bash
    streamlit run app.py
    ```
2.  Open your browser (usually at `http://localhost:8501`).
3.  Upload PDF resumes and click **Analyze**.

## Tech Stack

-   **Python**
-   **Streamlit**
-   **Google GenAI SDK**
-   **Pandas**
