# PDF-Based Chatbot for Introduction to Simulation

## About the Project

This project is a **PDF-based Question Answering Chatbot** that allows users to ask questions about the content of a PDF document. The chatbot uses semantic search and a large language model to retrieve relevant information from the PDF and provide detailed, context-aware answers.

The chatbot is designed to work with any PDF document, but it has been optimized for the "Introduction to Simulation" textbook content. Users can ask questions in natural language and receive accurate answers drawn directly from the document.

## Objective

The main objectives of this project are:

1. **Enable PDF Question Answering**: Allow users to query PDF documents using natural language questions
2. **Provide Accurate Answers**: Retrieve relevant content from the document and generate precise answers
3. **User-Friendly Interface**: Create a simple command-line interface for interacting with the PDF
4. **Efficient Retrieval**: Use semantic search to find the most relevant passages in the document

## Why We Chose This Model

We selected **FLAN-T5-Small** (google/flan-t5-small) as the language model for this chatbot for the following reasons:

### 1. Efficiency and Speed
- FLAN-T5-Small is a compact model (~300M parameters) that runs efficiently on consumer hardware
- Fast inference times make it suitable for real-time question answering
- Low memory footprint allows it to run without GPU acceleration

### 2. Instruction-Following Capability
- FLAN-T5 is specifically fine-tuned on instruction-following tasks
- It responds well to prompts that ask for answers "based on the given context"
- Better at understanding and following QA-style instructions compared to other models of similar size

### 3. Availability and Ease of Use
- Available through Hugging Face Transformers library
- No API costs or internet dependency after initial model download
- Works well with the sentence-transformers library for embeddings

### 4. Trade-off Considerations
- While larger models (FLAN-T5-Base, FLAN-T5-Large, or GPT-based models) would provide more accurate answers, they require significant memory resources
- FLAN-T5-Small provides a good balance between performance and accessibility for educational use

## Pipeline Explanation

The chatbot uses a **Retrieval-Augmented Generation (RAG)** pipeline consisting of the following stages:

### Pipeline Flow:

```
User Question → Embedding → Vector Search → Retrieve Chunks → Build Prompt → LLM Generate → Answer
```

### Detailed Pipeline Stages:

#### 1. PDF Loading (pdf_loader.py)
- Uses `pypdf` library to extract text from the PDF file
- Reads all pages and concatenates the text
- Handles the "Introduction-to-Simulation.pdf" document

#### 2. Text Chunking (text_splitter.py)
- Splits the extracted text into smaller chunks for better retrieval
- Uses sentence-based splitting with overlap (15 sentences per chunk, 7 sentence overlap)
- Overlap ensures context continuity between chunks

#### 3. Embedding Creation (embeddings.py)
- Uses `sentence-transformers` (all-MiniLM-L6-v2) to create semantic embeddings
- Each text chunk is converted to a 384-dimensional vector
- These embeddings capture the semantic meaning of the text

#### 4. Vector Storage (vector_store.py)
- Uses FAISS (Facebook AI Similarity Search) for efficient similarity search
- Implements cosine similarity using Inner Product (IP) with normalized vectors
- Stores all chunk embeddings for fast retrieval

#### 5. Query Processing (When user asks a question)
- Embeds the user's question using the same sentence-transformer model
- Searches the vector store for the most similar chunks
- Returns top-K (10) most relevant chunks

#### 6. Prompt Building (prompt.py)
- Constructs a prompt for the FLAN-T5 model
- Format: "Answer this question based on the text. Text: [context] Question: [question] Answer:"
- Uses the top retrieved chunks as context

#### 7. Answer Generation (generator.py)
- FLAN-T5-Small generates the answer based on the prompt
- Uses beam search (num_beams=4) for better quality
- Max token length set to 256 for complete sentences

#### 8. Post-Processing (chatbot.py)
- Validates the generated answer
- Filters out empty or invalid responses
- Returns the final answer to the user

## Output from the Chatbot

Below is a sample interaction with the chatbot:

![Chatbot Output](C:/Users/prsnn/Downloads/Task3.png)

### Sample Questions and Answers:

```
You: what is system
Bot: A system is a collection of components wherein individual 
     components are constrained by connecting interrelationships 
     such that the system as a whole fulfills some specific 
     functions in response to varying demands.

You: what is entity
Bot: An object that passes through the system

You: define simulation
Bot: Simulation

You: what is modelling
Bot: A blend of both art and science

You: what is physical model
Bot: Static
```

## Future Improvements

### 1. Model Upgrades
- Use FLAN-T5-Base or FLAN-T5-Large for better answer quality
- Consider fine-tuning the model on domain-specific data
- Explore open-source LLMs like Mistral or Llama for improved responses

### 2. Enhanced Retrieval
- Implement hybrid search (combining keyword and semantic search)
- Add re-ranking stage to improve chunk selection
- Use larger TOP_K values with cross-encoder re-ranking

### 3. User Interface
- Build a web-based GUI using Streamlit or Flask
- Add support for multiple PDFs
- Implement conversation history and context retention

### 4. Performance Optimization
- Add caching for embeddings to speed up startup
- Implement batch processing for multiple queries
- Optimize chunk size and overlap parameters

## What Can Be Done

### 1. Domain Adaptation
- Fine-tune the model on specific domains (medical, legal, technical)
- Create specialized prompts for different document types

### 2. Multi-Modal Support
- Add support for images and tables in PDFs
- Implement OCR for scanned documents
- Support for charts and graphs extraction

### 3. Advanced Features
- Implement citation highlighting (show which part of PDF the answer came from)
- Add confidence scores for answers
- Support for follow-up questions

### 4. Deployment
- Create a REST API for integration with other applications
- Deploy as a Docker container
- Build a Chrome extension for web PDF reading

## Dependencies

- `torch` - PyTorch for model inference
- `transformers` - Hugging Face transformers
- `sentence-transformers` - Sentence embedding models
- `faiss-cpu` - Facebook AI similarity search
- `pypdf` - PDF text extraction
- `numpy` - Numerical operations

## License

This project is for educational purposes.

## Acknowledgments

- FLAN-T5 model by Google Research
- Sentence-Transformers by Hugging Face
- FAISS by Facebook Research
