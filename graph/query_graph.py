from graph.connection import driver

def check_graph():
    with driver.session() as session:
        result = session.run("""
            MATCH (n)
            RETURN labels(n) AS node_type, count(n) AS total
        """)

        for record in result:
            print(record["node_type"], ":", record["total"])

if __name__ == "__main__":
    try:
        check_graph()
    finally:
        driver.close()