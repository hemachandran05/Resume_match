import os
import fitz
from flask import Flask, config, render_template, request
from sentence_transformers import SentenceTransformer
from werkzeug.utils import secure_filename
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

model = SentenceTransformer('all-MiniLM-L6-v2')
def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path) 
    text = ""
    for page in doc:
        text += page.get_text()
    return text.strip()

def compute_similarity(resume_text, job_description):
    embeddings = model.encode([resume_text, job_description])
    sim = cosine_similarity([embeddings[0]], [embeddings[1]])
    return round(sim[0][0] * 100, 2)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'resume' not in request.files:
            return "No resume file uploaded", 400
        
        file = request.files['resume']
        job_description = request.form['job_description']

        if file.filename == ''or job_description.strip() == '':
            return "invalid input", 400

        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        resume_text = extract_text_from_pdf(file_path)
        similarity_score = compute_similarity(resume_text, job_description)

        return render_template('index.html', similarity_score=similarity_score)
    return render_template('index.html', similarity_score=None)
    
if __name__ == '__main__':
    app.run(debug=True)

        


        
       