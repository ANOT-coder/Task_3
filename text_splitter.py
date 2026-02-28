import re

def split_text(text, max_sentences=20, overlap=10):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    current_chunk = []

    for i, sentence in enumerate(sentences):
        current_chunk.append(sentence)
        if len(current_chunk) >= max_sentences:
            chunks.append(" ".join(current_chunk))
            current_chunk = sentences[i - overlap + 1 : i + 1]  # overlap
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    return chunks