# 🤖 Automatic Text Summarization & Plagiarism Detection Using Transformer Models

A Smart NLP-Based Document Analysis System powered by Transformers, Machine Learning, and Flask.

![Project](https://img.shields.io/badge/PROJECT-NLP%20SYSTEM-blue)
![Technology](https://img.shields.io/badge/TECHNOLOGY-TRANSFORMERS-orange)
![Backend](https://img.shields.io/badge/BACKEND-FLASK-green)
![Language](https://img.shields.io/badge/LANGUAGE-PYTHON-yellow)

---

# 🚀 Overview

This project is an NLP-based web application that combines **Automatic Text Summarization and Plagiarism Detection**.

It uses Transformer-based DistilBART for abstractive summarization, TF-IDF for extractive summarization, and a hybrid plagiarism detection engine to identify copied or similar content.

The system helps users understand lengthy documents, generate meaningful summaries, and analyze content similarity through an interactive web dashboard.

---

# 📸 Project Screenshots

This section showcases the actual working interface and outputs of the project.

### 🏠 Main Dashboard
<img width="1357" height="636" alt="Screenshot 2026-12-31 152303" src="https://github.com/user-attachments/assets/c3b1d6ce-56fe-4a30-b41c-aebe35da1f0c" />


### 📝 Text Summarization Output
<img width="1341" height="633" alt="Screenshot 2026-12-31 152522" src="https://github.com/user-attachments/assets/70cf60f5-c286-477b-a68c-36ac47f168d2" />


### 📄 Document Upload
<img width="1340" height="636" alt="Screenshot 2026-12-31 153400" src="https://github.com/user-attachments/assets/030b9020-fe40-4bc4-900c-2583a5c8c9a2" />


### 🔍 Plagiarism Detection Dashboard
<img width="1338" height="636" alt="Screenshot 2026-12-31 152323" src="https://github.com/user-attachments/assets/40a25bd3-2d51-455a-bec7-e93dae166a56" />


### 📊 Plagiarism Detection Results
<img width="1341" height="635" alt="Screenshot 2026-12-31 153652" src="https://github.com/user-attachments/assets/009722d5-6836-4919-9b43-50260cd09072" />


> **Note:** Replace the sample image paths with your actual screenshot filenames. Store all screenshots inside the `screenshots` folder.

---

# ✨ Core Features

- **Abstractive Summarization** – Generates meaningful summaries using DistilBART.
- **Extractive Summarization** – Extracts important sentences using TF-IDF and TextRank.
- **Plagiarism Detection** – Identifies copied and similar content.
- **Hybrid Similarity Engine** – Uses TF-IDF Cosine Similarity and 3-Gram Jaccard Overlap.
- **Multi-Format Upload** – Supports TXT, PDF, and DOCX files.
- **Text Input** – Allows users to paste content directly.
- **Text Chunking** – Handles lengthy documents.
- **ROUGE Evaluation** – Evaluates summary quality using ROUGE metrics.
- **Similarity Scores** – Displays document similarity percentages.
- **Colour-Coded Highlights** – Highlights potentially copied or matching content.
- **Interactive Dashboard** – Modern Glassmorphism Dark Theme interface.

---

# 🔍 Plagiarism Detection Module

The plagiarism detection module analyzes documents to identify copied or similar content.

### Key Techniques

- **TF-IDF Vectorization:** Converts text into numerical representations.
- **Cosine Similarity:** Measures similarity between document vectors.
- **3-Gram Jaccard Overlap:** Identifies matching sequences of three words.
- **Hybrid Detection Engine:** Combines both techniques for similarity analysis.
- **Result Visualization:** Displays similarity scores and colour-coded matching content.

### Workflow

1. Upload or enter document content.
2. Preprocess and tokenize the text.
3. Convert text into TF-IDF vectors.
4. Calculate Cosine Similarity.
5. Perform 3-Gram Jaccard Overlap analysis.
6. Generate combined similarity results.
7. Display matching content and similarity scores.

---

# 🧠 NLP Concepts & Technologies

- Natural Language Processing (NLP)
- Transformer Architecture
- DistilBART Model
- Multi-Head Self-Attention
- Autoregressive Decoding
- TF-IDF Algorithm
- TextRank Algorithm
- Cosine Similarity
- 3-Gram Jaccard Overlap
- Extractive & Abstractive Summarization
- ROUGE Evaluation Metrics

---

# 🛠 Core Toolkit

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Transformer Model:** Hugging Face DistilBART
- **Deep Learning:** PyTorch
- **NLP Libraries:** NLTK, Scikit-learn
- **Document Processing:** PyPDF, Python-Docx
- **Frontend:** HTML5, CSS3, JavaScript
- **Design:** Glassmorphism UI
- **Evaluation:** ROUGE Metrics

---

# ⚙️ System Workflow

1. **Input:** Enter text or upload documents.
2. **Preprocessing:** Extract and clean document text.
3. **Text Chunking:** Divide lengthy documents into manageable sections.
4. **Abstractive Processing:** Generate summaries using DistilBART.
5. **Extractive Processing:** Extract important sentences using TF-IDF.
6. **Plagiarism Analysis:** Compare content using Cosine Similarity and 3-Gram Jaccard Overlap.
7. **Evaluation:** Calculate ROUGE scores and similarity results.
8. **Output:** Display summaries, plagiarism scores, and matching content.

---

# 📂 Project Structure

```text
nlp_text_summarizer/
│
├── app.py
├── summarizer.py
├── file_parser.py
├── requirements.txt
├── run.bat
├── README.md
│
├── screenshots/
│   ├── dashboard.png
│   ├── summarization.png
│   ├── document-upload.png
│   ├── plagiarism.png
│   └── plagiarism-results.png
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
└── templates/
    └── index.html
```

---

# ▶️ How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or Terminal.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

**Windows Users:** You can also launch the application by double-clicking `run.bat`.

---

# 🎓 Project Highlights

- Combines traditional NLP algorithms with modern Transformer technology.
- Integrates automatic text summarization and plagiarism detection.
- Demonstrates Extractive and Abstractive Summarization.
- Uses hybrid similarity techniques for content comparison.
- Provides interactive document analysis and visualization.
- Designed for practical NLP applications and academic demonstrations.

---

# 👨‍💻 Developed By

## Meet Darji

**NLP Mini Project | Natural Language Processing**

Exploring the power of Artificial Intelligence, Machine Learning, and modern NLP technologies.
