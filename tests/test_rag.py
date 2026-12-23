from rag.retriever import retrieve_documents


def test_retriever_returns_list():
    results = retrieve_documents(
        "suspicious financial transaction",
        top_k=3
    )

    assert isinstance(results, list)


def test_retriever_returns_relevant_fields():
    results = retrieve_documents(
        "high risk transaction",
        top_k=3
    )

    for item in results:
        assert isinstance(item, dict)