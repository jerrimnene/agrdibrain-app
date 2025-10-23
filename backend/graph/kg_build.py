from neo4j import GraphDatabase
import json, os, pathlib

# Neo4j connection details
uri = "bolt://localhost:7687"
user = os.getenv("NEO4J_USER", "neo4j")
password = os.getenv("NEO4J_PASS", "test")

driver = GraphDatabase.driver(uri, auth=(user, password))

DATA_PATH = pathlib.Path("/Users/providencemtendereki/zim_ai_factory/data_processed/zim_texts.jsonl")

def load_docs():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"❌ Cannot find {DATA_PATH}")
    with open(DATA_PATH) as f:
        for line in f:
            yield json.loads(line)

def create_nodes(tx, doc):
    tx.run(
        """
        MERGE (d:Document {name:$name})
        SET d.text = $text
        """,
        name=doc["file"],
        text=doc["text"]
    )

def build_graph():
    with driver.session() as session:
        for doc in load_docs():
            session.execute_write(create_nodes, doc)
    print("✅ Knowledge Graph nodes created in Neo4j.")

if __name__ == "__main__":
    build_graph()
