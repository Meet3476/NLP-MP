import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

os.makedirs('poster_assets', exist_ok=True)

def create_tri_model_architecture_diagram():
    """Create a high-contrast architecture diagram clearly showcasing all 3 models."""
    fig, ax = plt.subplots(figsize=(14, 3.2), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 3.2)
    ax.axis('off')

    # 1. Inputs
    r1 = patches.FancyBboxPatch((0.2, 0.4), 2.2, 2.4, boxstyle="round,pad=0.08,rounding_size=0.15", ec="#2563eb", fc="#eff6ff", lw=2)
    ax.add_patch(r1)
    ax.text(1.3, 2.4, "INPUT DOCUMENTS", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#2563eb")
    ax.plot([0.35, 2.25], [2.15, 2.15], color="#2563eb", lw=1, alpha=0.5)
    ax.text(1.3, 1.25, "• Text / Paste\n• PDF (pypdf)\n• DOCX (python-docx)\n• Target & Reference", ha='center', va='center', fontsize=8, color='#334155', linespacing=1.25)

    # 2. Preprocessing
    r2 = patches.FancyBboxPatch((2.8, 0.4), 2.2, 2.4, boxstyle="round,pad=0.08,rounding_size=0.15", ec="#4f46e5", fc="#eef2ff", lw=2)
    ax.add_patch(r2)
    ax.text(3.9, 2.4, "PREPROCESSING", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#4f46e5")
    ax.plot([2.95, 4.85], [2.15, 2.15], color="#4f46e5", lw=1, alpha=0.5)
    ax.text(3.9, 1.25, "• Text Cleaning\n• Stopword Filtering\n• Tokenization\n• Chunking (400 words)", ha='center', va='center', fontsize=8, color='#334155', linespacing=1.25)

    # 3. TRI-MODEL CORE ENGINE (Center stage)
    r3 = patches.FancyBboxPatch((5.4, 0.2), 3.8, 2.8, boxstyle="round,pad=0.08,rounding_size=0.2", ec="#7c3aed", fc="#f5f3ff", lw=2.5)
    ax.add_patch(r3)
    ax.text(7.3, 2.75, "TRI-MODEL NLP ENGINE", ha='center', va='center', fontsize=10.5, fontweight='bold', color="#7c3aed")
    
    # Submodel 1
    m1 = patches.FancyBboxPatch((5.6, 1.9), 3.4, 0.65, boxstyle="round,pad=0.05", ec="#6366f1", fc="#ffffff", lw=1.2)
    ax.add_patch(m1)
    ax.text(7.3, 2.22, "Model 1: DistilBART (Abstractive Transformer)", ha='center', va='center', fontsize=7.8, fontweight='bold', color="#4338ca")

    # Submodel 2
    m2 = patches.FancyBboxPatch((5.6, 1.1), 3.4, 0.65, boxstyle="round,pad=0.05", ec="#f59e0b", fc="#ffffff", lw=1.2)
    ax.add_patch(m2)
    ax.text(7.3, 1.42, "Model 2: TF-IDF Ranker (Extractive Baseline)", ha='center', va='center', fontsize=7.8, fontweight='bold', color="#b45309")

    # Submodel 3
    m3 = patches.FancyBboxPatch((5.6, 0.3), 3.4, 0.65, boxstyle="round,pad=0.05", ec="#10b981", fc="#ffffff", lw=1.2)
    ax.add_patch(m3)
    ax.text(7.3, 0.62, "Model 3: Plagiarism & Similarity Detector", ha='center', va='center', fontsize=7.8, fontweight='bold', color="#047857")

    # 4. Evaluation Engine
    r4 = patches.FancyBboxPatch((9.6, 0.4), 2.0, 2.4, boxstyle="round,pad=0.08,rounding_size=0.15", ec="#059669", fc="#ecfdf5", lw=2)
    ax.add_patch(r4)
    ax.text(10.6, 2.4, "METRICS ENGINE", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#059669")
    ax.plot([9.75, 11.45], [2.15, 2.15], color="#059669", lw=1, alpha=0.5)
    ax.text(10.6, 1.25, "• ROUGE-1, 2, L F1\n• Compression %\n• Plagiarism %\n• Sentence Alignment", ha='center', va='center', fontsize=8, color='#334155', linespacing=1.25)

    # 5. UI Dashboard
    r5 = patches.FancyBboxPatch((12.0, 0.4), 1.8, 2.4, boxstyle="round,pad=0.08,rounding_size=0.15", ec="#0f172a", fc="#f8fafc", lw=2)
    ax.add_patch(r5)
    ax.text(12.9, 2.4, "WEB DASHBOARD", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#0f172a")
    ax.plot([12.15, 13.65], [2.15, 2.15], color="#0f172a", lw=1, alpha=0.5)
    ax.text(12.9, 1.25, "• Dual Modules\n• Copy & Download\n• Color Highlights\n  (Red, Yellow, Green)", ha='center', va='center', fontsize=7.8, color='#334155', linespacing=1.25)

    # Arrows
    arrow_props = dict(arrowstyle="->", lw=2.2, color='#475569', mutation_scale=15)
    ax.annotate("", xy=(2.75, 1.6), xytext=(2.45, 1.6), arrowprops=arrow_props)
    ax.annotate("", xy=(5.35, 1.6), xytext=(5.05, 1.6), arrowprops=arrow_props)
    ax.annotate("", xy=(9.55, 1.6), xytext=(9.25, 1.6), arrowprops=arrow_props)
    ax.annotate("", xy=(11.95, 1.6), xytext=(11.65, 1.6), arrowprops=arrow_props)

    plt.tight_layout()
    output_path = 'poster_assets/poster_architecture_diagram.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight', transparent=False, facecolor='white')
    plt.close()
    print(f"[+] Saved {output_path}")

def create_plagiarism_workflow_diagram():
    """Create a visual 6-step diagram of the 3rd model (Plagiarism Detection Workflow)."""
    fig, ax = plt.subplots(figsize=(14, 2.2), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 2.2)
    ax.axis('off')

    steps = [
        ("1. Input", "Upload Paper,\nNotes or Paste", "#3b82f6"),
        ("2. Extraction", "Extract Text from\nTXT / PDF / DOCX", "#6366f1"),
        ("3. Preprocess", "Clean Symbols &\nNormalize Words", "#8b5cf6"),
        ("4. Comparison", "Compare against\nReference Corpus", "#ec4899"),
        ("5. Similarity", "Cosine Vector &\n3-Gram Overlap", "#f59e0b"),
        ("6. Output", "Plagiarism % &\nColored Highlights", "#10b981")
    ]

    box_w = 1.9
    box_h = 1.7
    x_positions = [0.2, 2.5, 4.8, 7.1, 9.4, 11.7]

    for i, (stitle, sdesc, scol) in enumerate(steps):
        x = x_positions[i]
        rect = patches.FancyBboxPatch((x, 0.25), box_w, box_h,
                                      boxstyle="round,pad=0.06,rounding_size=0.15",
                                      ec=scol, fc="#ffffff", lw=2)
        ax.add_patch(rect)
        
        # Header banner
        banner = patches.FancyBboxPatch((x + 0.05, 1.35), box_w - 0.1, 0.55,
                                        boxstyle="round,pad=0.04,rounding_size=0.1",
                                        ec=scol, fc=scol, lw=1)
        ax.add_patch(banner)
        ax.text(x + box_w/2, 1.62, stitle, ha='center', va='center', fontsize=8.5, fontweight='bold', color='white')
        ax.text(x + box_w/2, 0.8, sdesc, ha='center', va='center', fontsize=7.5, color='#1e293b', linespacing=1.2)

        # Arrow
        if i < len(steps) - 1:
            ax.annotate("", xy=(x + box_w + 0.28, 1.1), xytext=(x + box_w + 0.02, 1.1),
                        arrowprops=dict(arrowstyle="->", lw=2, color=scol, mutation_scale=14))

    plt.tight_layout()
    output_path = 'poster_assets/poster_plagiarism_workflow.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight', transparent=False, facecolor='white')
    plt.close()
    print(f"[+] Saved {output_path}")

if __name__ == '__main__':
    create_tri_model_architecture_diagram()
    create_plagiarism_workflow_diagram()
