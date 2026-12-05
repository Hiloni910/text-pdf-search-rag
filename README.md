# Text & PDF Search with RAG

A small document-question-answering project exploring retrieval-augmented generation (RAG) with LangChain. The repository includes a C++ text corpus, a sample PDF, and a Jupyter notebook for experimenting with document loading, embeddings, FAISS vector search, and question answering. It also includes a separate Streamlit chat app powered by a local Ollama model.

## Repository contents

- `cppQ&A.ipynb` — notebook experiments for loading and querying the included C++ material.
- `cppApp.py` — a Streamlit RAG app that retrieves relevant passages from `CppData.txt` and answers with Ollama.
- `CppData.txt` — sample text corpus used by the notebook.
- `Attentions is all you need.pdf` — sample PDF document.
- `app.py` — a simple Streamlit chat interface using LangChain and Ollama (`gemma2:2b`). This app is a standalone chatbot; it does not currently connect to the document-retrieval pipeline.
- `requirements.txt` — Python dependencies.

## Requirements

- Python 3.9 or newer
- [Ollama](https://ollama.com/) for the chat app
- Jupyter Notebook or JupyterLab to run the notebook

## Setup

1. Clone the repository and move into its directory:

   ```bash
   git clone https://github.com/Hiloni910/text-pdf-search-rag.git
   cd text-pdf-search-rag
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, activate it with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. If you plan to use the Streamlit chat app, start Ollama and download the configured model:

   ```bash
   ollama pull gemma2:2b
   ```

## Run the Streamlit chat app

With Ollama running and the model available, launch:

```bash
streamlit run app.py
```

Streamlit will print a local URL where you can open the chat interface.

## Run the C++ RAG app

The app builds a FAISS index from `CppData.txt` using Hugging Face embeddings. Start Ollama and download the configured model:

```bash
ollama pull gemma2:2b
streamlit run cppApp.py
```

The PDF is not currently connected to this app; it retrieves passages from the C++ text corpus.

## Explore the RAG notebook

Start Jupyter from the repository directory so the notebook can find `CppData.txt`:

```bash
jupyter notebook
```

Then open `cppQ&A.ipynb` and run its cells in order. The notebook and the included sample files are provided for experimentation; the PDF is not automatically processed by `app.py`.

## Technologies

- [LangChain](https://www.langchain.com/) for document and language-model workflows
- [Hugging Face Sentence Transformers](https://www.sbert.net/) for embedding models
- [FAISS](https://github.com/facebookresearch/faiss) for vector similarity search
- [Streamlit](https://streamlit.io/) for the chat interface
- [Ollama](https://ollama.com/) for local model inference

## Notes

The repository contains both RAG notebook experiments and a basic standalone chat app. The current `app.py` sends the user's question directly to Ollama; it does not retrieve context from the PDF or text corpus. To use the RAG flow, run the notebook and follow its retrieval steps.
