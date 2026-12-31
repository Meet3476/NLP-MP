import re
import math
from collections import Counter

STOPWORDS = {
    'the', 'is', 'at', 'which', 'on', 'a', 'an', 'and', 'or', 'in', 'to', 'of',
    'for', 'with', 'by', 'as', 'that', 'it', 'this', 'be', 'are', 'was', 'were',
    'from', 'at', 'have', 'has', 'had', 'not', 'but', 'what', 'all', 'were', 'when',
    'we', 'there', 'can', 'an', 'your', 'which', 'their', 'if', 'will', 'each', 'about',
    'also', 'more', 'than', 'been', 'other', 'into', 'some', 'then', 'them', 'these',
    'those', 'such', 'using', 'used', 'from', 'over', 'under', 'between', 'through'
}

def split_into_sentences(text: str) -> list[str]:
    """Split text into sentences cleanly."""
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if len(s.strip()) > 5]

def tokenize_words(text: str, remove_stopwords: bool = True) -> list[str]:
    """Tokenize text into lowercase alphanumeric words."""
    words = re.findall(r'\b[a-zA-Z0-9]+\b', text.lower())
    if remove_stopwords:
        words = [w for w in words if w not in STOPWORDS]
    return words

def compute_cosine_similarity(text1: str, text2: str) -> float:
    """Compute TF-IDF / Term Frequency Cosine Similarity between two texts."""
    words1 = tokenize_words(text1, remove_stopwords=True)
    words2 = tokenize_words(text2, remove_stopwords=True)

    if not words1 or not words2:
        return 0.0

    vec1 = Counter(words1)
    vec2 = Counter(words2)

    intersection = set(vec1.keys()) & set(vec2.keys())
    numerator = sum(vec1[x] * vec2[x] for x in intersection)

    sum1 = sum(val ** 2 for val in vec1.values())
    sum2 = sum(val ** 2 for val in vec2.values())
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    if not denominator:
        return 0.0
    return float(numerator) / denominator

def get_ngrams(words: list[str], n: int = 3) -> set:
    """Generate n-grams set from words list."""
    if len(words) < n:
        return {tuple(words)} if words else set()
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}

def compute_ngram_jaccard(text1: str, text2: str, n: int = 3) -> float:
    """Compute N-gram overlap / Jaccard similarity to catch verbatim copied phrases."""
    words1 = tokenize_words(text1, remove_stopwords=False)
    words2 = tokenize_words(text2, remove_stopwords=False)

    ngrams1 = get_ngrams(words1, n=n)
    ngrams2 = get_ngrams(words2, n=n)

    if not ngrams1 or not ngrams2:
        return 0.0

    intersection = ngrams1.intersection(ngrams2)
    return len(intersection) / len(ngrams1)

def compare_sentence_similarity(s1: str, s2: str) -> float:
    """Hybrid similarity score combining Cosine similarity and N-gram overlap."""
    cos_sim = compute_cosine_similarity(s1, s2)
    ngram_sim = compute_ngram_jaccard(s1, s2, n=3)
    # Give weight to both conceptual similarity (cosine) and sequence copying (n-grams)
    return (0.6 * cos_sim) + (0.4 * ngram_sim)

def detect_plagiarism(suspect_text: str, reference_text: str) -> dict:
    """
    Core Plagiarism Detection Engine.
    Compares suspect document against reference document.
    Outputs:
    - Overall Plagiarism %
    - Unique Content %
    - Exact & Paraphrased matching breakdown
    - Sentence-by-sentence alignment
    - Highlighted HTML
    """
    suspect_sentences = split_into_sentences(suspect_text)
    reference_sentences = split_into_sentences(reference_text)

    if not suspect_sentences:
        raise ValueError("Suspect document does not contain valid sentences.")
    if not reference_sentences:
        raise ValueError("Reference document does not contain valid sentences.")

    matched_segments = []
    highlighted_tokens = []
    
    plagiarized_word_count = 0
    total_suspect_words = sum(len(s.split()) for s in suspect_sentences)
    exact_matches_count = 0
    paraphrased_matches_count = 0

    for idx, s_sent in enumerate(suspect_sentences):
        words_in_sent = len(s_sent.split())
        best_score = 0.0
        best_ref_match = ""

        for r_sent in reference_sentences:
            sim = compare_sentence_similarity(s_sent, r_sent)
            if sim > best_score:
                best_score = sim
                best_ref_match = r_sent

        # Classification thresholds
        if best_score >= 0.65:
            status = "exact"  # High / Direct match
            exact_matches_count += 1
            plagiarized_word_count += words_in_sent
            highlight_class = "plag-exact"
        elif best_score >= 0.40:
            status = "paraphrased"  # Paraphrased match
            paraphrased_matches_count += 1
            plagiarized_word_count += (words_in_sent * 0.7)  # Proportional attribution
            highlight_class = "plag-paraphrase"
        else:
            status = "unique"  # Original content
            highlight_class = "plag-unique"

        matched_segments.append({
            "sentence_index": idx + 1,
            "suspect_sentence": s_sent,
            "matched_reference_sentence": best_ref_match if status != "unique" else "",
            "similarity_score_pct": round(best_score * 100, 1),
            "status": status
        })

        highlighted_tokens.append(
            f'<span class="{highlight_class}" title="Match Score: {round(best_score * 100, 1)}% ({status.upper()})">{s_sent}</span>'
        )

    # Document-level metrics
    global_cosine = compute_cosine_similarity(suspect_text, reference_text) * 100
    global_ngram = compute_ngram_jaccard(suspect_text, reference_text, n=3) * 100

    if total_suspect_words > 0:
        sentence_plag_pct = (plagiarized_word_count / total_suspect_words) * 100
    else:
        sentence_plag_pct = 0.0

    # Composite similarity score
    overall_similarity = (0.5 * sentence_plag_pct) + (0.35 * global_cosine) + (0.15 * global_ngram)
    overall_similarity = min(100.0, max(0.0, round(overall_similarity, 1)))
    unique_pct = round(100.0 - overall_similarity, 1)

    exact_pct = round((exact_matches_count / len(suspect_sentences)) * 100, 1)
    paraphrased_pct = round((paraphrased_matches_count / len(suspect_sentences)) * 100, 1)

    return {
        "overall_similarity_pct": overall_similarity,
        "unique_pct": unique_pct,
        "exact_match_pct": exact_pct,
        "paraphrased_match_pct": paraphrased_pct,
        "global_cosine_similarity_pct": round(global_cosine, 1),
        "total_suspect_sentences": len(suspect_sentences),
        "total_reference_sentences": len(reference_sentences),
        "total_suspect_words": total_suspect_words,
        "highlighted_html": " ".join(highlighted_tokens),
        "matched_segments": matched_segments
    }
