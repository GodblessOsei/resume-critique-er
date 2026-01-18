# AI Resume Critiquer

A Streamlit web application that uses OpenAI's GPT-4 to provide intelligent feedback on your resume.

## Features

- **PDF & Text Support**: Upload resumes in PDF or TXT format
- **AI-Powered Analysis**: Get detailed feedback from an expert career coach AI
- **Targeted Feedback**: Customize analysis by specifying your target job role
- **Structured Insights**: Receives analysis covering:
  - Content clarity and impact
  - Skills presentation
  - Experience descriptions
  - Role-specific recommendations

## Quick Start

### Prerequisites

- Python 3.12+
- OpenAI API key

### Installation

1. Clone or download the project
2. Install dependencies using `uv`:
   ```bash
   uv sync
   ```

3. Create a `.env` file and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

### Running the App

```bash
streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Upload your resume (PDF or TXT file)
2. Enter the job role you're targeting (optional)
3. Click "Analyze Resume"
4. Review the AI-generated feedback

## Technologies

- **Streamlit**: Web interface
- **OpenAI GPT-4 Mini**: AI analysis
- **PyPDF2**: PDF text extraction
- **python-dotenv**: Environment variable management
