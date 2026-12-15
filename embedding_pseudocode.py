# PSEUDOCODE: OPENAI EMBEDDINGS

index_metadata = {
    "provider": "OpenAI",
    "model": "text-embedding-3-small",
    "dimension": 1536
}

for workshop in workshops:

    text = workshop["title"] + " " + workshop["description"]

    vector = OpenAI.embed(
        text,
        model=index_metadata["model"]
    )

    vector_database.insert(
        id=workshop["id"],
        vector=vector,
        metadata={
            "title": workshop["title"],
            "category": workshop["category"],
            "date": workshop["date"],
            "provider": index_metadata["provider"],
            "model": index_metadata["model"]
        }
    )


# QUERY

query_vector = OpenAI.embed(
    user_query,
    model=index_metadata["model"]
)

results = vector_database.search(
    query_vector,
    top_k=3
)


# PSEUDOCODE: GEMINI EMBEDDINGS

gemini_metadata = {
    "provider": "Google Gemini",
    "model": "gemini-embedding-001"
}

for workshop in workshops:

    vector = Gemini.embed(
        workshop["description"],
        model=gemini_metadata["model"]
    )

    database.insert(
        id=workshop["id"],
        vector=vector,
        metadata={
            "provider": "Google Gemini",
            "model": gemini_metadata["model"],
            "category": workshop["category"]
        }
    )