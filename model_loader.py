from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

def load_model():
    
    # Using FLAN-T5-small for better memory efficiency
    model_name = "google/flan-t5-small"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    # move to GPU if available
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = model.to(device)

    return tokenizer, model