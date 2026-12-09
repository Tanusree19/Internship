from tools.calculator import calculator
from tools.doc_search import doc_search


def test_calculator():
    assert calculator(25, 35) == 60


def test_doc_search_faiss():
    assert "FAISS" in doc_search("Explain FAISS")


def test_doc_search_mongodb():
    assert "MongoDB" in doc_search("Explain MongoDB")


def test_doc_search_neo4j():
    assert "Neo4j" in doc_search("Explain Neo4j")


def test_doc_search_object_storage():
    assert "Sealos" in doc_search("Explain object storage")


def test_doc_search_unknown():
    assert doc_search("Explain something unknown") == "No matching project information found."


def test_calculator_zero():
    assert calculator(0, 0) == 0


def test_calculator_negative():
    assert calculator(-10, 5) == -5


if __name__ == "__main__":
    test_calculator()
    test_doc_search_faiss()
    test_doc_search_mongodb()
    test_doc_search_neo4j()
    test_doc_search_object_storage()
    test_doc_search_unknown()
    test_calculator_zero()
    test_calculator_negative()

    print("All 8 Week 4 tests passed!")