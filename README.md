# AI Recruitment System - Project Setup

## Project Structure
This repository follows a modular architecture for AI-driven recruitment:

- `data/`: Storage for resumes and job descriptions.
- `parsers/`: Logic for PDF/Docx text extraction.
- `ats_engine/`: Core Applicant Tracking System logic.
- `screening_ai/`: AI models for candidate filtering.
- `interview_ai/`: AI agents for candidate interaction.
- `scoring/`: Evaluation and ranking algorithms.
- `utils/`: Logging and shared helper functions.
- `tests/`: Automated validation scripts.

## Setup Instructions
1. Initialize virtual environment: `python -m venv venv`
2. Activate: `.\venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`