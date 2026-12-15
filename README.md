# Independent Workshop Search Engine

## 1. Project Overview

This project implements an independent search engine for eight fictional workshop descriptions.

It supports lexical search using TF-IDF and semantic search using Sentence Transformers.

## 2. Technologies Used

- Python 3.10+
- NumPy
- Scikit-learn
- Sentence Transformers
- JSON

## 3. Features

- Eight workshop records with unique IDs.
- Title, category, date and description fields.
- Lexical search and semantic search.
- Top-three search results with similarity scores.
- Exact keyword, synonym, misspelling and paraphrase queries.
- Rare course-code search.
- Unrelated query testing.
- Insert, update, upsert and delete.
- Cosine similarity and Euclidean distance.
- Zero-vector handling.
- Embedding model metadata.

## 4. Installation

Create and activate a virtual environment.

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Execution Commands

Run lexical search:

```bash
python main.py
```

Run semantic search:

```bash
python main.py --semantic
```

Run vector calculations:

```bash
python -m src.vector_operations
```

The semantic model requires an initial download if it is not already cached.

## 6. Lexical vs Semantic Search

Lexical search compares character n-gram patterns.

Semantic search uses learned sentence embeddings to recognize related meanings.

Lexical search can fail when two sentences use different words to express the same concept.

For example:

- Query: Learn how computers recognize images.
- Description: Introduction to computer vision and visual recognition.

A lexical approach may give a weak score because the words differ.

A learned embedding model may recognize their semantic relationship.

Exact keyword searches, particularly rare course codes, can favor lexical matching.

## 7. Vector Representation

Three vectors:

A = (1, 0)

B = (1, 1)

C = (0, 1)

Cosine similarity of A and B = 0.7071.

Cosine similarity of A and C = 0.

Euclidean distance of A and B = 1.

Euclidean distance of A and C = 1.4142.

Therefore, B is closer to A under both measures.

## 8. OpenAI and Gemini

The embedding pseudocode demonstrates indexing and querying with OpenAI and Google Gemini.

Each index records its provider, model identifier and vector dimension.

Vectors from different models must not be mixed.

## 9. Vector Database Comparison

FAISS is appropriate for lightweight offline vector search.

ChromaDB provides local vector storage and metadata filtering.

Pinecone is appropriate for managed cloud vector search.

A migration is appropriate when local storage, filtering or scaling requirements exceed the current implementation.

## 10. Known Limitations

- The lexical implementation is character-based rather than a full natural-language understanding system.
- Semantic search depends on the selected pretrained model.
- Similarity scores are not calibrated probabilities.
- Search thresholds require evaluation against independent test queries.
- OpenAI and Gemini examples are pseudocode, not executable integrations.
- The initial project uses JSON storage rather than a production vector database.

## 11. Execution Mode

Local Python application.

Lexical search runs locally. Semantic search may require internet access for the initial model download.

## 12. Reproducibility and Security

No API keys are required for the implemented search engine.

Do not commit virtual environments, private data, model caches or `.env` files.
