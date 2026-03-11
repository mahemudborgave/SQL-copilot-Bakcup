"""
Script to index MySQL database schema into Qdrant vector database
Run this once to populate the vector DB with your schema information
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.text2sql.query_generator_2 import Text2SQL
from core.helper import print_colored

def index_database_schema():
    """
    Initialize the Text2SQL engine which will automatically
    index the database schema into Qdrant
    """
    
    print_colored("Starting database schema indexing...", "cyan")
    
    try:
        # Initialize the SQL Engine - this should trigger schema indexing
        sql_engine = Text2SQL(
            model_name="gpt-4o-mini",
            api_key="",  # Will use env variable
            db_type='mysql',
            host='mysql',
            port=3306,
            username='rockwell',
            password='12345',
            database='rockwelldb',
            add_additional_context=True,
            max_attempts=10
        )
        
        print_colored("✓ Database schema indexed successfully!", "green")
        print_colored(f"✓ Collection ID: {sql_engine.collection_name}", "green")
        
        # Check if data was actually indexed
        from qdrant_client import QdrantClient
        client = QdrantClient(url="http://qdrant:6333")
        
        count = client.count(collection_name=sql_engine.collection_name)
        print_colored(f"✓ Total points in collection: {count.count}", "green")
        
        if count.count == 0:
            print_colored("⚠ Warning: No points were indexed. Check if database has tables.", "yellow")
        else:
            print_colored("✓ Schema indexing complete!", "green")
            
    except Exception as e:
        print_colored(f"✗ Error during schema indexing: {str(e)}", "red")
        raise

if __name__ == "__main__":
    index_database_schema()