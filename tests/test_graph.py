from graph.connection import driver


def test_neo4j_connection():
    with driver.session() as session:
        result = session.run(
            "RETURN 1 AS value"
        )
        assert result.single()["value"] == 1


def test_graph_contains_transactions():
    with driver.session() as session:
        result = session.run(
            "MATCH (t:Transaction) RETURN count(t) AS total"
        )
        assert result.single()["total"] > 0


def test_graph_contains_customers():
    with driver.session() as session:
        result = session.run(
            "MATCH (c:Customer) RETURN count(c) AS total"
        )
        assert result.single()["total"] > 0