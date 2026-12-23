
import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv(override=True)

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")

if not all([URI, USERNAME, PASSWORD]):
    raise ValueError("Neo4j credentials missing from .env")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


def test_connection():
    with driver.session() as session:
        result = session.run(
            "RETURN 'Neo4j connected!' AS message"
        )
        print(result.single()["message"])


if __name__ == "__main__":
    try:
        test_connection()
    finally:
        driver.close()
