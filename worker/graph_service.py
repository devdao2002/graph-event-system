from neo4j import GraphDatabase
import os

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)

def process_task(payload):

    with driver.session() as session:
        session.execute_write(create_graph, payload)

def create_graph(tx, payload):

    tx.run("""
        MERGE (t:Task {id: $id})
        SET t.title = $title
        WITH t
        UNWIND $depends_on AS dep
        MERGE (d:Task {id: dep})
        MERGE (t)-[:DEPENDS_ON]->(d)
    """, payload)