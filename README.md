ATS Resume Screening System

This project is an intelligent resume screening application designed to assist recruiters in evaluating candidate resumes efficiently. The system compares a candidate’s resume with a given job description and generates an ATS (Applicant Tracking System) score based on textual similarity.

The application uses Natural Language Processing (NLP) techniques such as text preprocessing, TF-IDF vectorization, and cosine similarity to measure how closely a resume matches the job requirements.

Key Features:
- Upload resume in PDF format
- Extract text using pdfplumber
- Clean and preprocess text using NLTK
- Compare resume with job description
- Generate ATS score (percentage match)
- Simple and interactive UI using Streamlit
- Instant decision: Selected or Rejected based on threshold

Technologies Used:
- Python
- Streamlit
- pdfplumber
- NLTK
- Scikit-learn
- Pandas, NumPy

How It Works:
1. User uploads a resume and enters job description
2. System extracts and cleans text
3. Converts text into TF-IDF vectors
4. Calculates cosine similarity
5. Displays ATS score and selection result

This project helps reduce manual effort in resume screening and ensures a faster, more consistent hiring process.
