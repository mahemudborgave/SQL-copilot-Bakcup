docker exec sql_analyst_container python - << 'EOF'
from qdrant_client import QdrantClient

client = QdrantClient(url="http://qdrant:6333")

points, next_page = client.scroll(
    collection_name="0215db82-50cf-5768-a182-0eeca5983911_collection",
    limit=20,
    with_payload=True,
    with_vectors=False
)

for p in points:
    print("\nID:", p.id)
    print("Payload:", p.payload)
    print("----------------------------------")
EOF
