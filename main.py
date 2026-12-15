import argparse

from src.lexical_search import LexicalSearch
from src.semantic_search import SemanticSearch
from src.vector_operations import vector_demo
from src.crud_operations import WorkshopCRUD


def display_results(query, results, threshold=0.12):

    print("\nQUERY:", query)
    print("-" * 70)

    if not results:
        print("No results found.")
        return

    for result in results:
        print(
            f"ID: {result['id']} | "
            f"Title: {result['title']} | "
            f"Category: {result['category']} | "
            f"Date: {result['date']} | "
            f"Score: {result['score']:.4f}"
        )

    best = results[0]

    print("\nHighest scoring result:")
    print(best["id"], best["title"])

    if best["score"] >= threshold:
        print("Display decision: YES")
    else:
        print("Display decision: NO (below threshold)")


def run_search(engine, queries):

    for query in queries:
        results = engine.search(query, top_k=3)
        display_results(query, results)


def crud_demo():

    crud = WorkshopCRUD()

    print("\nCRUD OPERATIONS")
    print("=" * 70)

    record1 = {
        "id": "W009",
        "title": "Artificial Intelligence Workshop",
        "category": "Artificial Intelligence",
        "date": "2026-12-28",
        "course_code": "AI101",
        "description": "Introduction to artificial intelligence and intelligent systems."
    }

    record2 = {
        "id": "W010",
        "title": "Web Development Basics",
        "category": "Programming",
        "date": "2026-12-29",
        "course_code": "WD101",
        "description": "Learn HTML, CSS and JavaScript for website development."
    }

    print("Initial size:", len(crud.load()))

    print("After inserting W009:", crud.insert(record1))
    print("After inserting W010:", crud.insert(record2))

    updated_record = {
        "id": "W009",
        "title": "Advanced Artificial Intelligence",
        "category": "Artificial Intelligence",
        "date": "2026-12-30",
        "course_code": "AI201",
        "description": "Advanced AI, neural networks and deep learning."
    }

    print("After updating W009:", crud.upsert(updated_record))

    print("\nUpdated record:")
    print(crud.get("W009"))

    print("\nQuery verification:")

    engine = LexicalSearch()
    results = engine.search("neural networks deep learning")

    for result in results:
        print(result)

    print("\nDelete W009")
    print("Size after delete:", crud.delete("W009"))

    engine = LexicalSearch()
    results = engine.search("Advanced Artificial Intelligence")

    deleted_found = any(
        result["id"] == "W009"
        for result in results
    )

    print("Deleted W009 still appears:", deleted_found)

    print("\nDelete W010")
    print("Final size:", crud.delete("W010"))

    print("Original eight records restored.")


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--semantic",
        action="store_true",
        help="Run Sentence Transformers semantic search"
    )

    args = parser.parse_args()

    if args.semantic:
        engine = SemanticSearch()
        print("Search mode: Semantic")
        print("Model:", engine.model_id)
        threshold = 0.30
    else:
        engine = LexicalSearch()
        print("Search mode: Lexical TF-IDF")
        threshold = 0.20

    queries = [
        "Python Programming Fundamentals",
        "Predictive models and intelligent learning",
        "cybersecurty awarness",
        "What is the weather in Hyderabad?",
        "PY101",
        "How can I build software using Python coding?"
    ]

    print("\nWORKSHOP SEARCH ENGINE")
    print("=" * 70)

    run_search(engine, queries)

    vector_demo()

    crud_demo()


if __name__ == "__main__":
    main()