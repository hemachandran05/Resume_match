# Resume Score

A simple Flask web application that evaluates how well a candidate's resume matches a given job description. The app uses a sentence-transformer model to compute semantic similarity between the text extracted from an uploaded PDF resume and a typed job description, then presents a percentage score.

## Features

- PDF resume upload
- Job description input
- Text extraction via PyMuPDF (`fitz`)
- Embedding generation using `sentence-transformers`
- Cosine similarity scoring displayed on the web interface
- Basic responsive styling with a clean user interface

## Requirements

- Python 3.8+
- Flask
- PyMuPDF (`fitz`)
- sentence-transformers
- scikit-learn

Dependencies are listed in `requirements.txt` and `pyproject.toml`.

## Setup

```bash
# create and activate a virtual environment (Windows example)
python -m venv venv
venv\Scripts\activate

# install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python app.py
```

Then open a browser at `http://127.0.0.1:5000/`, upload your resume (PDF) and paste or type the job description. Click **Check Score** to see the similarity percentage.

Uploaded resumes are stored in the `uploads/` folder. Adjust `app.config['UPLOAD_FOLDER']` as needed.

## Project Structure

```
D:/Resume Score/
├── app.py
├── requirements.txt
├── pyproject.toml
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── uploads/             # created at runtime
└── README.md
```

## License

MIT License (or choose an appropriate license)
