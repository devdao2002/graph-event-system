from fastapi import APIRouter
from neo4j import GraphDatabase
from app.core.config import settings

router = APIRouter(prefix="/query", tags=["Query"])

driver = GraphDatabase.driver(
    settings.NEO4J_URI,
    auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
)

@router.get("/{task_id}")
def get_dependencies(task_id: str):

    with driver.session() as session:
        result = session.run("""
            MATCH (t:Task {id:$id})-[:DEPENDS_ON]->(d)
            RETURN d.id AS id, d.title AS title
        """, {"id": task_id})

        return [record.data() for record in result]