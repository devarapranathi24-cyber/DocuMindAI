# DocuMind AI

DocuMind AI is an intelligent document question-answering assistant built using Python, Streamlit, FAISS and Google Gemini.

## Features

- Upload PDF and TXT documents.
- Extract text from uploaded documents.
- Split text into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store embeddings using FAISS.
- Retrieve relevant document chunks using similarity search.
- Generate answers using Google Gemini.

## Technologies Used

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- FAISS
- Google Gemini API
- NumPy

## Installation

1. Clone this repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a `.env` file in the project folder and add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

5. Start the application:

   streamlit run app.py

## Author

Pranathi Reddy
