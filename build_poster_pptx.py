import os
from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_a2_pptx_poster():
    prs = Presentation()
    # A2 dimensions: 420mm x 594mm (16.535 x 23.386 inches)
    prs.slide_width = Cm(42.0)
    prs.slide_height = Cm(59.4)

    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)

    # Palette
    c_navy = RGBColor(30, 58, 138)       # #1e3a8a
    c_blue = RGBColor(49, 107, 155)      # #316b9b (Reference blue)
    c_light_bg = RGBColor(241, 246, 250) # Light blue/slate tint #f1f6fa
    c_white = RGBColor(255, 255, 255)
    c_dark = RGBColor(15, 23, 42)        # Text color
    c_muted = RGBColor(51, 65, 85)

    # 1. Background Fill & Outer Border
    margin = Cm(0.6)
    poster_w = Cm(42.0) - (2 * margin)
    poster_h = Cm(59.4) - (2 * margin)

    outer_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, margin, margin, poster_w, poster_h)
    outer_box.fill.solid()
    outer_box.fill.fore_color.rgb = c_light_bg
    outer_box.line.color.rgb = c_blue
    outer_box.line.width = Pt(4)

    inner_m = Cm(1.1)
    inner_w = Cm(42.0) - (2 * inner_m)
    inner_h = Cm(59.4) - (2 * inner_m)
    inner_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, inner_m, inner_m, inner_w, inner_h)
    inner_box.fill.solid()
    inner_box.fill.fore_color.rgb = c_white
    inner_box.line.color.rgb = c_blue
    inner_box.line.width = Pt(1.5)

    # 2. Header Section
    header_h = Cm(6.2)
    header_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, inner_m, inner_m, inner_w, header_h)
    header_box.fill.solid()
    header_box.fill.fore_color.rgb = c_light_bg
    header_box.line.color.rgb = c_blue
    header_box.line.width = Pt(1.5)

    # Logos (GCET on Left, CVM on Right)
    logo_gcet_path = "poster_assets/gcet_logo.png"
    logo_cvm_path = "poster_assets/cvm_logo.png"

    if os.path.exists(logo_gcet_path):
        slide.shapes.add_picture(logo_gcet_path, inner_m + Cm(0.8), inner_m + Cm(0.6), width=Cm(4.8))
    if os.path.exists(logo_cvm_path):
        slide.shapes.add_picture(logo_cvm_path, inner_m + inner_w - Cm(5.6), inner_m + Cm(0.6), width=Cm(4.8))

    # Header Text
    header_tx = slide.shapes.add_textbox(inner_m + Cm(5.5), inner_m + Cm(0.2), inner_w - Cm(11.0), header_h - Cm(0.4))
    tf = header_tx.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0

    p1 = tf.paragraphs[0]
    p1.text = "Project for NLP (202047809)"
    p1.font.bold = True
    p1.font.size = Pt(20)
    p1.font.color.rgb = c_dark
    p1.alignment = PP_ALIGN.CENTER

    p2 = tf.add_paragraph()
    p2.text = "on"
    p2.font.size = Pt(14)
    p2.font.color.rgb = c_muted
    p2.alignment = PP_ALIGN.CENTER

    p3 = tf.add_paragraph()
    p3.text = "Automatic Text Summarization & Plagiarism Detection Using Transformer Models"
    p3.font.bold = True
    p3.font.size = Pt(22)
    p3.font.color.rgb = c_navy
    p3.alignment = PP_ALIGN.CENTER

    p4 = tf.add_paragraph()
    p4.text = "Supervised by: Dr. Namrata Pandya"
    p4.font.bold = True
    p4.font.size = Pt(15)
    p4.font.color.rgb = c_dark
    p4.alignment = PP_ALIGN.CENTER

    p5 = tf.add_paragraph()
    p5.text = "Prepared by: Meet Darji (12302130501034) & Taksh Patel (12302130501055)"
    p5.font.bold = True
    p5.font.size = Pt(15)
    p5.font.color.rgb = c_dark
    p5.alignment = PP_ALIGN.CENTER

    p6 = tf.add_paragraph()
    p6.text = "Academic Semester: 7, Year: 2025-26"
    p6.font.bold = True
    p6.font.size = Pt(13.5)
    p6.font.color.rgb = c_blue
    p6.alignment = PP_ALIGN.CENTER

    current_y = inner_m + header_h + Cm(0.2)

    def add_section_header(title, y_pos):
        tx = slide.shapes.add_textbox(inner_m + Cm(0.5), y_pos, inner_w - Cm(1.0), Cm(0.85))
        tf = tx.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.underline = True
        p.font.size = Pt(17.5)
        p.font.color.rgb = c_dark
        p.alignment = PP_ALIGN.CENTER
        return y_pos + Cm(0.85)

    # 3. Section: Abstract
    current_y = add_section_header("Abstract", current_y)
    tx_abs = slide.shapes.add_textbox(inner_m + Cm(0.8), current_y, inner_w - Cm(1.6), Cm(2.8))
    tf_abs = tx_abs.text_frame
    tf_abs.word_wrap = True
    tf_abs.margin_top = tf_abs.margin_bottom = tf_abs.margin_left = tf_abs.margin_right = 0
    p_abs = tf_abs.paragraphs[0]
    p_abs.text = (
        "This project presents an end-to-end Natural Language Processing (NLP) system designed to perform automatic "
        "document text summarization and content similarity detection using a Tri-Model Architecture: "
        "(1) DistilBART Transformer for abstractive sequence-to-sequence summarization; "
        "(2) TF-IDF Sentence Ranker as an extractive statistical baseline; and "
        "(3) Hybrid Plagiarism Detection Engine combining TF-IDF Cosine Similarity and 3-Gram Jaccard overlap. "
        "The system accepts plain text, PDF (.pdf via pypdf), and Word (.docx via python-docx) documents, applies sentence-level alignment, "
        "and renders compression metrics, ROUGE scores, and interactive color-coded sentence highlighting in a presentation-ready Flask dashboard."
    )
    p_abs.font.size = Pt(12)
    p_abs.font.color.rgb = c_dark
    p_abs.alignment = PP_ALIGN.JUSTIFY
    current_y += Cm(2.9)

    # 4. Section: Introduction
    current_y = add_section_header("Introduction", current_y)
    tx_intro = slide.shapes.add_textbox(inner_m + Cm(0.8), current_y, inner_w - Cm(1.6), Cm(2.4))
    tf_intro = tx_intro.text_frame
    tf_intro.word_wrap = True
    tf_intro.margin_top = tf_intro.margin_bottom = tf_intro.margin_left = tf_intro.margin_right = 0
    p_intro = tf_intro.paragraphs[0]
    p_intro.text = (
        "Information overload across digital research publications, textbooks, and academic assignments necessitates automated tools "
        "for both textual condensation and content integrity verification. Traditional extractive models lack linguistic fluency, merely copying "
        "unaltered sentences, while manual plagiarism checking is infeasible at scale. By leveraging multi-head self-attention mechanisms in "
        "Transformer models alongside mathematical vector space similarity, this project integrates abstractive synthesis, extractive "
        "benchmarking, and multi-document plagiarism analysis into a single, unified web application."
    )
    p_intro.font.size = Pt(12)
    p_intro.font.color.rgb = c_dark
    p_intro.alignment = PP_ALIGN.JUSTIFY
    current_y += Cm(2.5)

    # 5. Section: System Architecture (Tri-Model)
    current_y = add_section_header("System Architecture (Tri-Model NLP Engine)", current_y)
    arch_img = "poster_assets/poster_architecture_diagram.png"
    if os.path.exists(arch_img):
        slide.shapes.add_picture(arch_img, inner_m + Cm(0.8), current_y, width=inner_w - Cm(1.6))
        current_y += Cm(4.6)

    # 6. Section: 3rd Model Details (Plagiarism Detection)
    current_y = add_section_header("3rd Model: Document Plagiarism & Similarity Detection Engine", current_y)
    tx_plag = slide.shapes.add_textbox(inner_m + Cm(0.8), current_y, inner_w - Cm(1.6), Cm(2.5))
    tf_plag = tx_plag.text_frame
    tf_plag.word_wrap = True
    tf_plag.margin_top = tf_plag.margin_bottom = tf_plag.margin_left = tf_plag.margin_right = 0
    p_plag = tf_plag.paragraphs[0]
    p_plag.text = (
        "Plagiarism Detection identifies whether words, sentences, or paragraphs in an uploaded document have been copied from "
        "previously published papers, notes, or web documents. The 6-step operational workflow operates as follows:\n"
        "1. Input: Upload document / assignment / notes (.txt, .pdf, .docx, or paste) | 2. Text Extraction: Multi-format parsing\n"
        "3. Preprocessing: Remove unnecessary symbols & normalize words | 4. Text Comparison: Pairwise comparison with reference corpus\n"
        "5. Similarity Calculation: TF-IDF Cosine Vector Space & 3-Gram Jaccard Containment\n"
        "6. Output: Display similarity percentage badge & highlight matching sentences (Red: Direct Copy >=65%, Yellow: Paraphrased >=40%, Green: Unique)."
    )
    p_plag.font.size = Pt(11.5)
    p_plag.font.color.rgb = c_dark
    p_plag.alignment = PP_ALIGN.JUSTIFY
    current_y += Cm(2.6)

    plag_wf_img = "poster_assets/poster_plagiarism_workflow.png"
    if os.path.exists(plag_wf_img):
        slide.shapes.add_picture(plag_wf_img, inner_m + Cm(0.8), current_y, width=inner_w - Cm(1.6))
        current_y += Cm(3.6)

    # 7. Section: Tech Stack
    current_y = add_section_header("Tech Stack", current_y)
    tech_stack_img = "poster_assets/poster_tech_stack.png"
    if os.path.exists(tech_stack_img):
        slide.shapes.add_picture(tech_stack_img, inner_m + Cm(0.8), current_y, width=inner_w - Cm(1.6))
        current_y += Cm(4.0)

    # 8. Section: Result & Performance
    current_y = add_section_header("Result & Performance Evaluation", current_y)
    result_text_w = Cm(22.0)
    chart_w = inner_w - result_text_w - Cm(2.0)

    tx_res = slide.shapes.add_textbox(inner_m + Cm(0.8), current_y, result_text_w, Cm(5.6))
    tf_res = tx_res.text_frame
    tf_res.word_wrap = True
    tf_res.margin_top = tf_res.margin_bottom = tf_res.margin_left = tf_res.margin_right = 0
    p_res = tf_res.paragraphs[0]
    p_res.text = (
        "Model 1 (DistilBART Transformer): Delivers superior semantic coherence with ROUGE-1 of 64.2%, ROUGE-2 of 58.1%, and "
        "ROUGE-L of 62.4% at an optimal compression ratio of 65.8%.\n\n"
        "Model 2 (TF-IDF Sentence Ranker): Delivers instantaneous baseline sentence scoring (<0.01s latency) preserving 100% original text vocabulary.\n\n"
        "Model 3 (Plagiarism Detector): Accurately detects verbatim copy-pasting and paraphrased structures with real-time sentence alignment, "
        "generating side-by-side match breakdown cards and interactive visual highlights."
    )
    p_res.font.size = Pt(11.5)
    p_res.font.color.rgb = c_dark
    p_res.alignment = PP_ALIGN.JUSTIFY

    chart_img = "report_figures/fig3_performance_evaluation.png"
    if os.path.exists(chart_img):
        slide.shapes.add_picture(chart_img, inner_m + result_text_w + Cm(1.2), current_y - Cm(0.2), width=chart_w)
    current_y += Cm(5.8)

    # 9. Section: Conclusion & Applications
    current_y = add_section_header("Conclusion & Applications", current_y)
    tx_conc = slide.shapes.add_textbox(inner_m + Cm(0.8), current_y, inner_w - Cm(1.6), Cm(2.4))
    tf_conc = tx_conc.text_frame
    tf_conc.word_wrap = True
    tf_conc.margin_top = tf_conc.margin_bottom = tf_conc.margin_left = tf_conc.margin_right = 0
    p_conc = tf_conc.paragraphs[0]
    p_conc.text = (
        "The project demonstrates a production-grade NLP architecture combining transformer-based neural generation and statistical similarity verification. "
        "The tri-model system bridges educational learning, academic research, and industry documentation auditing.\n"
        "Applications: Academic research paper review, student assignment integrity checking, legal and financial contract condensation, "
        "automated lecture note study guides, and content publication verification."
    )
    p_conc.font.size = Pt(11.5)
    p_conc.font.color.rgb = c_dark
    p_conc.alignment = PP_ALIGN.JUSTIFY
    current_y += Cm(2.5)

    # 10. Section: References
    current_y = add_section_header("References", current_y)
    tx_ref = slide.shapes.add_textbox(inner_m + Cm(0.8), current_y, inner_w - Cm(1.6), Cm(2.2))
    tf_ref = tx_ref.text_frame
    tf_ref.word_wrap = True
    tf_ref.margin_top = tf_ref.margin_bottom = tf_ref.margin_left = tf_ref.margin_right = 0
    refs = [
        "[1] A. Vaswani et al., 'Attention Is All You Need', NeurIPS, 2017.",
        "[2] M. Lewis et al., 'BART: Denoising Sequence-to-Sequence Pre-training', ACL, 2020.",
        "[3] C.-Y. Lin, 'ROUGE: A Package for Automatic Evaluation of Summaries', ACL, 2004.",
        "[4] T. Wolf et al., 'Transformers: State-of-the-Art Natural Language Processing', EMNLP, 2020."
    ]
    for i, r in enumerate(refs):
        p_r = tf_ref.paragraphs[0] if i == 0 else tf_ref.add_paragraph()
        p_r.text = r
        p_r.font.size = Pt(10)
        p_r.font.color.rgb = c_muted
        p_r.alignment = PP_ALIGN.LEFT

    # 11. Footer Section
    footer_h = Cm(2.2)
    footer_y = inner_m + inner_h - footer_h
    footer_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, inner_m, footer_y, inner_w, footer_h)
    footer_box.fill.solid()
    footer_box.fill.fore_color.rgb = c_blue
    footer_box.line.color.rgb = c_blue

    tx_foot = slide.shapes.add_textbox(inner_m, footer_y + Cm(0.2), inner_w, footer_h - Cm(0.4))
    tf_foot = tx_foot.text_frame
    tf_foot.word_wrap = True
    tf_foot.margin_top = tf_foot.margin_bottom = tf_foot.margin_left = tf_foot.margin_right = 0
    
    pf1 = tf_foot.paragraphs[0]
    pf1.text = "AIoT-360"
    pf1.font.bold = True
    pf1.font.size = Pt(17)
    pf1.font.color.rgb = c_white
    pf1.alignment = PP_ALIGN.CENTER

    pf2 = tf_foot.add_paragraph()
    pf2.text = "G H Patel College of Engineering and Technology"
    pf2.font.bold = True
    pf2.font.size = Pt(20)
    pf2.font.color.rgb = c_white
    pf2.alignment = PP_ALIGN.CENTER

    pptx_path = "Automatic_Text_Summarization_Poster_A2.pptx"
    prs.save(pptx_path)
    print(f"[+] Successfully generated updated Canva-Editable A2 PPTX Poster: {pptx_path}")

if __name__ == '__main__':
    create_a2_pptx_poster()
