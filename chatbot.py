from pdf_loader import load_pdf_text
from text_splitter import split_text
from embeddings import create_embeddings, embed_query
from vector_store import VectorStore
from prompt import build_prompt
from model_loader import load_model
from generator import generate_answer

PDF_PATH = "E:/AI_ML_Tasks/Task3/Content/Introduction-to-Simulation.pdf"
TOP_K = 10

def main():
    print("Loading PDF...")
    text = load_pdf_text(PDF_PATH)
    chunks = split_text(text, max_sentences=15, overlap=7)

    print(f"Created {len(chunks)} text chunks")
    print("Creating embeddings...")
    embeddings = create_embeddings(chunks)
    store = VectorStore(embeddings)

    tokenizer, model = load_model()

    print("PDF Chatbot ready. Ask questions (type 'exit' to quit).\n")

    while True:
        question = input("You: ").strip()
        if question.lower() == "exit":
            break

        q_embedding = embed_query(question)
        indices = store.search(q_embedding, top_k=TOP_K)
        relevant_chunks = [chunks[i] for i in indices]

        if not relevant_chunks:
            print("Bot: The answer is not available in the document.\n")
            continue

        prompt = build_prompt(relevant_chunks, question)
        answer = generate_answer(prompt, tokenizer, model)

        # Check if answer is valid
        if not answer.strip() or len(answer.strip()) < 3:
            answer = "The answer is not available in the document."
        # Check for obviously wrong answers
        elif answer.lower() in [question.lower(), question.lower() + ".", question.lower() + "?"]:
            answer = "The answer is not available in the document."

        print(f"Bot: {answer}\n")

if __name__ == "__main__":
    main()