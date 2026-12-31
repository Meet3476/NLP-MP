import os
from reportlab.lib.pagesizes import A2
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def draw_poster_canvas(canvas_obj, doc):
    canvas_obj.saveState()
    w, h = A2
    # Margin
    m_outer = 16
    m_inner = 30

    # Outer rounded border
    canvas_obj.setStrokeColor(colors.HexColor("#316b9b"))
    canvas_obj.setFillColor(colors.HexColor("#f1f6fa"))
    canvas_obj.setLineWidth(3.5)
    canvas_obj.roundRect(m_outer, m_outer, w - 2*m_outer, h - 2*m_outer, 15, fill=1, stroke=1)

    # Inner white card
    canvas_obj.setFillColor(colors.white)
    canvas_obj.setLineWidth(1.5)
    canvas_obj.rect(m_inner, m_inner, w - 2*m_inner, h - 2*m_inner, fill=1, stroke=1)

    # Header background box
    header_h = 175
    canvas_obj.setFillColor(colors.HexColor("#f1f6fa"))
    canvas_obj.rect(m_inner, h - m_inner - header_h, w - 2*m_inner, header_h, fill=1, stroke=1)

    # Header Logos (GCET on left, CVM on right)
    logo_gcet = "poster_assets/gcet_logo.png"
    logo_cvm = "poster_assets/cvm_logo.png"
    if os.path.exists(logo_gcet):
        canvas_obj.drawImage(logo_gcet, m_inner + 25, h - m_inner - header_h + 20, width=130, height=130, preserveAspectRatio=True, mask='auto')
    if os.path.exists(logo_cvm):
        canvas_obj.drawImage(logo_cvm, w - m_inner - 155, h - m_inner - header_h + 20, width=130, height=130, preserveAspectRatio=True, mask='auto')

    # Footer banner
    footer_h = 68
    canvas_obj.setFillColor(colors.HexColor("#316b9b"))
    canvas_obj.setStrokeColor(colors.HexColor("#316b9b"))
    canvas_obj.rect(m_inner, m_inner, w - 2*m_inner, footer_h, fill=1, stroke=1)

    # Footer text
    canvas_obj.setFillColor(colors.white)
    canvas_obj.setFont("Helvetica-Bold", 18)
    canvas_obj.drawCentredString(w / 2.0, m_inner + 40, "AIoT-360")
    canvas_obj.setFont("Helvetica-Bold", 21)
    canvas_obj.drawCentredString(w / 2.0, m_inner + 16, "G H Patel College of Engineering and Technology")

    canvas_obj.restoreState()

def build_a2_pdf_poster():
    pdf_path = "Automatic_Text_Summarization_Poster_A2.pdf"
    w, h = A2

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A2,
        leftMargin=50,
        rightMargin=50,
        topMargin=42,
        bottomMargin=80
    )

    styles = getSampleStyleSheet()

    # Custom styles
    st_title_sub = ParagraphStyle('TopSub', fontName='Helvetica-Bold', fontSize=19, leading=23, alignment=1, textColor=colors.HexColor("#0f172a"))
    st_title_on = ParagraphStyle('TopOn', fontName='Helvetica', fontSize=13, leading=17, alignment=1, textColor=colors.HexColor("#475569"))
    st_title_main = ParagraphStyle('MainTitle', fontName='Helvetica-Bold', fontSize=22, leading=26, alignment=1, textColor=colors.HexColor("#1e3a8a"))
    st_super = ParagraphStyle('Super', fontName='Helvetica-Bold', fontSize=15, leading=19, alignment=1, textColor=colors.HexColor("#0f172a"))
    st_prep = ParagraphStyle('Prep', fontName='Helvetica-Bold', fontSize=15, leading=19, alignment=1, textColor=colors.HexColor("#0f172a"))
    st_sem = ParagraphStyle('Sem', fontName='Helvetica-Bold', fontSize=13, leading=17, alignment=1, textColor=colors.HexColor("#316b9b"))

    st_sec_head = ParagraphStyle('SecHead', fontName='Helvetica-Bold', fontSize=17, leading=21, alignment=1, textColor=colors.HexColor("#0f172a"), spaceBefore=8, spaceAfter=3)
    st_body = ParagraphStyle('Body', fontName='Helvetica', fontSize=11.6, leading=15.5, alignment=4, textColor=colors.HexColor("#0f172a"), spaceAfter=4)
    st_ref = ParagraphStyle('Ref', fontName='Helvetica', fontSize=10, leading=13.5, alignment=0, textColor=colors.HexColor("#334155"), spaceAfter=2)

    story = []

    # Header Content
    story.append(Paragraph("Project for NLP (202047809)", st_title_sub))
    story.append(Paragraph("on", st_title_on))
    story.append(Paragraph("Automatic Text Summarization &amp; Plagiarism Detection Using Transformer Models", st_title_main))
    story.append(Spacer(1, 3))
    story.append(Paragraph("Supervised by: Dr. Namrata Pandya", st_super))
    story.append(Paragraph("Prepared by: Meet Darji (12302130501034) &amp; Taksh Patel (12302130501055)", st_prep))
    story.append(Paragraph("Academic Semester: 7, Year: 2025-26", st_sem))
    story.append(Spacer(1, 26))

    # Abstract
    story.append(Paragraph("<u>Abstract</u>", st_sec_head))
    story.append(Paragraph(
        "This project presents an end-to-end Natural Language Processing (NLP) system designed to perform automatic "
        "document text summarization and content similarity detection using a <b>Tri-Model Architecture</b>: "
        "(1) <b>DistilBART Transformer</b> for abstractive sequence-to-sequence summarization; "
        "(2) <b>TF-IDF Sentence Ranker</b> as an extractive statistical baseline; and "
        "(3) <b>Hybrid Plagiarism Detection Engine</b> combining TF-IDF Cosine Similarity and 3-Gram Jaccard overlap. "
        "The system accepts plain text, PDF (.pdf via pypdf), and Word (.docx via python-docx) documents, applies sentence-level alignment, "
        "and renders compression metrics, ROUGE scores, and interactive color-coded sentence highlighting in a presentation-ready Flask dashboard.", st_body
    ))
    story.append(Spacer(1, 2))

    # Introduction
    story.append(Paragraph("<u>Introduction</u>", st_sec_head))
    story.append(Paragraph(
        "Information overload across digital research publications, textbooks, and academic assignments necessitates automated tools "
        "for both textual condensation and content integrity verification. Traditional extractive models lack linguistic fluency, merely copying "
        "unaltered sentences, while manual plagiarism checking is infeasible at scale. By leveraging multi-head self-attention mechanisms in "
        "Transformer models alongside mathematical vector space similarity, this project integrates abstractive synthesis, extractive "
        "benchmarking, and multi-document plagiarism analysis into a single, unified web application.", st_body
    ))
    story.append(Spacer(1, 2))

    # System Architecture (Tri-Model)
    story.append(Paragraph("<u>System Architecture (Tri-Model NLP Engine)</u>", st_sec_head))
    if os.path.exists("poster_assets/poster_architecture_diagram.png"):
        story.append(RLImage("poster_assets/poster_architecture_diagram.png", width=w - 100, height=140))
    story.append(Spacer(1, 2))

    # Dedicated Section: 3rd Model Details
    story.append(Paragraph("<u>3rd Model: Document Plagiarism &amp; Similarity Detection Engine</u>", st_sec_head))
    story.append(Paragraph(
        "<b>Plagiarism Detection</b> is a specialized NLP technique used to identify whether words, sentences, or paragraphs in an uploaded "
        "assignment or research paper have been copied or paraphrased from previously published literature, notes, or web documents. "
        "The 6-step operational workflow functions as follows: "
        "<br/><b>1. Input:</b> Ingests student submissions or target documents (.txt, .pdf, .docx, or paste). "
        "| <b>2. Text Extraction:</b> Extracts clean text via PyPDF and python-docx stream parsers. "
        "| <b>3. Preprocessing:</b> Eliminates symbols, filters stopwords, and tokenizes into sentences. "
        "| <b>4. Text Comparison:</b> Computes pairwise similarity against reference documents or the built-in corpus. "
        "| <b>5. Similarity Calculation:</b> Combines TF-IDF Vector Cosine Similarity with 3-Gram Jaccard Containment. "
        "| <b>6. Output:</b> Displays the overall similarity percentage badge and renders color-coded sentence highlights "
        "(<font color='#dc2626'><b>Red: Direct Match &ge;65%</b></font>, <font color='#d97706'><b>Yellow: Paraphrased &ge;40%</b></font>, and <font color='#16a34a'><b>Green: Unique</b></font>).", st_body
    ))
    if os.path.exists("poster_assets/poster_plagiarism_workflow.png"):
        story.append(RLImage("poster_assets/poster_plagiarism_workflow.png", width=w - 100, height=110))
    story.append(Spacer(1, 2))

    # Tech Stack
    story.append(Paragraph("<u>Tech Stack</u>", st_sec_head))
    if os.path.exists("poster_assets/poster_tech_stack.png"):
        story.append(RLImage("poster_assets/poster_tech_stack.png", width=w - 100, height=115))
    story.append(Spacer(1, 2))

    # Result & Performance Evaluation
    story.append(Paragraph("<u>Result &amp; Performance Evaluation</u>", st_sec_head))
    res_text = (
        "<b>Model 1 (DistilBART Transformer):</b> Delivers high abstractive fluency with ROUGE-1 of 64.2%, ROUGE-2 of 58.1%, and ROUGE-L of 62.4% "
        "at an optimal compression ratio of 65.8%.<br/>"
        "<b>Model 2 (TF-IDF Sentence Ranker):</b> Provides instantaneous baseline sentence scoring (&lt;0.01s latency) preserving 100% original vocabulary.<br/>"
        "<b>Model 3 (Plagiarism Detector):</b> Accurately detects verbatim copy-pasting and paraphrased structures with real-time sentence alignment, "
        "generating side-by-side match breakdown cards and interactive visual highlights."
    )
    chart_img_path = "report_figures/fig3_performance_evaluation.png"
    if os.path.exists(chart_img_path):
        p_res = Paragraph(res_text, st_body)
        img_chart = RLImage(chart_img_path, width=370, height=195)
        t_data = [[p_res, img_chart]]
        res_table = Table(t_data, colWidths=[w - 100 - 390, 390])
        res_table.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('RIGHTPADDING', (0,0), (0,0), 12),
            ('LEFTPADDING', (1,0), (1,0), 4),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(res_table)
    else:
        story.append(Paragraph(res_text, st_body))
    story.append(Spacer(1, 2))

    # Conclusion & Applications
    story.append(Paragraph("<u>Conclusion &amp; Applications</u>", st_sec_head))
    story.append(Paragraph(
        "The project demonstrates a production-grade NLP architecture combining transformer-based neural generation and statistical similarity verification. "
        "The tri-model system bridges educational learning, academic research, and industry documentation auditing.<br/>"
        "<b>Applications:</b> Academic research paper review, student assignment integrity checking, legal and financial contract condensation, "
        "automated lecture note study guides, and content publication verification.", st_body
    ))
    story.append(Spacer(1, 2))

    # References
    story.append(Paragraph("<u>References</u>", st_sec_head))
    refs = [
        "[1] A. Vaswani et al., 'Attention Is All You Need', Advances in Neural Information Processing Systems (NeurIPS), 2017.",
        "[2] M. Lewis et al., 'BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation', ACL, 2020.",
        "[3] C.-Y. Lin, 'ROUGE: A Package for Automatic Evaluation of Summaries', Text Summarization Branches Out, ACL, 2004.",
        "[4] T. Wolf et al., 'Transformers: State-of-the-Art Natural Language Processing', EMNLP System Demonstrations, 2020."
    ]
    for r in refs:
        story.append(Paragraph(r, st_ref))

    doc.build(story, onFirstPage=draw_poster_canvas)
    print(f"[+] Successfully generated A2 Vector PDF with 3rd Model: {pdf_path}")

if __name__ == '__main__':
    build_a2_pdf_poster()
