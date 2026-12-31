import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from file_parser import parse_file, clean_extracted_text
from summarizer import summarize_text
from plagiarism_detector import detect_plagiarism

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB Max Upload Size
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx', 'doc'}

DEFAULT_REFERENCE_CORPUS = """
Natural Language Processing (NLP) is an interdisciplinary subfield of artificial intelligence, computer science, and linguistics.
It enables computers to process, understand, and generate natural human language in text and speech.
Automatic text summarization is the process of shortening a set of data computationally, to create a subset that represents the most important or relevant information within the original content.
Transformer models, introduced in Attention Is All You Need, utilize multi-head self-attention mechanisms to compute dependencies in parallel.
Plagiarism detection involves identifying textual similarity between an uploaded paper and previously published documents or assignments.
Cosine similarity calculates the cosine of the angle between two multi-dimensional feature vectors to quantify text similarity.
N-gram analysis and sequence alignment help flag verbatim copying and paraphrased sentences across academic texts.
"""

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/model-info', methods=['GET'])
def get_model_info():
    """Return model specifications and NLP concepts for presentation."""
    info = {
        "title": "Automatic Text Summarization & Plagiarism Detection Suite",
        "primary_model": {
            "name": "DistilBART-CNN-12-6 (Hugging Face)",
            "architecture": "Transformer Encoder-Decoder Sequence-to-Sequence Model",
            "type": "Abstractive Summarization",
            "parameters": "306 Million Parameters",
            "pretraining_dataset": "CNN/DailyMail News Corpus",
            "key_features": [
                "Self-Attention mechanism (Multi-Head Attention)",
                "Generates new coherent sentences (Abstractive)",
                "Distilled version of BART Large for fast CPU inference",
                "Positional Encoding & Autoregressive Decoder"
            ]
        },
        "baseline_model": {
            "name": "TF-IDF / TextRank Algorithm",
            "type": "Extractive Summarization",
            "mechanism": "Selects existing key sentences based on word frequency & sentence vector weighting"
        },
        "plagiarism_module": {
            "name": "Hybrid Cosine & N-Gram Plagiarism Detector",
            "algorithms": [
                "TF-IDF Vector Space Cosine Similarity",
                "3-Gram Jaccard Containment Index",
                "Sentence-Level Alignment & Heuristic Highlighting"
            ]
        },
        "evaluation_metrics": [
            {"metric": "ROUGE-1 / 2 / L", "description": "N-gram and Longest Common Subsequence recall and F1 overlap scores."},
            {"metric": "Compression Ratio", "description": "Percentage reduction in total word count."},
            {"metric": "Plagiarism %", "description": "Ratio of matching/paraphrased words vs original document."}
        ]
    }
    return jsonify(info)

@app.route('/api/summarize', methods=['POST'])
def handle_summarize():
    """Handle text paste or uploaded file for text summarization."""
    try:
        model_type = request.form.get('model_type', 'transformer')
        length_setting = request.form.get('length', 'medium')
        source_name = "Pasted Text"
        input_text = ""

        # Check if request has JSON payload instead of FormData
        if request.is_json:
            data = request.get_json()
            input_text = data.get('text', '')
            model_type = data.get('model_type', 'transformer')
            length_setting = data.get('length', 'medium')
            source_name = "Pasted Text"
        elif 'file' in request.files and request.files['file'].filename != '':
            uploaded_file = request.files['file']
            if not allowed_file(uploaded_file.filename):
                return jsonify({"error": "Unsupported file format. Please upload .txt, .pdf, or .docx files."}), 400
            
            input_text, filename = parse_file(uploaded_file)
            source_name = secure_filename(filename)
        else:
            input_text = request.form.get('text', '')

        cleaned_text = clean_extracted_text(input_text)
        if not cleaned_text:
            return jsonify({"error": "No valid text provided to summarize. Please enter text or upload a document."}), 400

        # Enforce minimum length requirement
        if len(cleaned_text.split()) < 15:
            return jsonify({"error": "Input text is too short to summarize. Please provide at least 15 words."}), 400

        # Perform summarization
        result = summarize_text(cleaned_text, model_type=model_type, length_setting=length_setting)
        result["source_name"] = source_name
        result["input_text_snippet"] = cleaned_text[:300] + ("..." if len(cleaned_text) > 300 else "")

        return jsonify(result), 200

    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        print(f"[Server Error] {e}")
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500

@app.route('/api/check-plagiarism', methods=['POST'])
def handle_plagiarism():
    """Endpoint to compare suspect document against reference document or corpus."""
    try:
        suspect_text = ""
        reference_text = ""
        suspect_source = "Pasted Text"
        reference_source = "Reference Corpus"

        # 1. Parse Suspect Text / File
        if 'suspect_file' in request.files and request.files['suspect_file'].filename != '':
            uploaded = request.files['suspect_file']
            if not allowed_file(uploaded.filename):
                return jsonify({"error": "Unsupported suspect file format. Use .txt, .pdf, or .docx."}), 400
            suspect_text, filename = parse_file(uploaded)
            suspect_source = secure_filename(filename)
        else:
            suspect_text = request.form.get('suspect_text', '')

        # 2. Parse Reference Text / File (Optional; falls back to default corpus)
        if 'reference_file' in request.files and request.files['reference_file'].filename != '':
            uploaded = request.files['reference_file']
            if not allowed_file(uploaded.filename):
                return jsonify({"error": "Unsupported reference file format. Use .txt, .pdf, or .docx."}), 400
            reference_text, filename = parse_file(uploaded)
            reference_source = secure_filename(filename)
        else:
            reference_text = request.form.get('reference_text', '').strip()
            if not reference_text:
                reference_text = DEFAULT_REFERENCE_CORPUS
                reference_source = "Built-in Academic Corpus"

        clean_suspect = clean_extracted_text(suspect_text)
        clean_reference = clean_extracted_text(reference_text)

        if not clean_suspect or len(clean_suspect.split()) < 5:
            return jsonify({"error": "Please provide at least 5 words in the suspect document to analyze."}), 400
        if not clean_reference or len(clean_reference.split()) < 5:
            return jsonify({"error": "Reference document is too short for similarity comparison."}), 400

        result = detect_plagiarism(clean_suspect, clean_reference)
        result["suspect_source"] = suspect_source
        result["reference_source"] = reference_source

        return jsonify(result), 200

    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        print(f"[Plagiarism Server Error] {e}")
        return jsonify({"error": f"Plagiarism analysis failed: {str(e)}"}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"[*] Starting Automatic Text Summarization Server on http://127.0.0.1:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
