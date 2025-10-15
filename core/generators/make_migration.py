import sys
from datetime import datetime

def create_migration(name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{name}.py"
    
    template = f'''from core.database.migration_base import Migration
from core.database.schema_builder import Schema, id, string, integer, boolean, timestamp

class {name.title().replace('_', '')}(Migration):
    def __init__(self):
        super().__init__("{name}")
    
    def up(self):
        # Example: Create table
        # columns = [
        #     id(),
        #     string("name", nullable=False),
        #     string("email", unique=True)
        # ]
        # sql = Schema.create_table("table_name", columns)
        
        # Example: Add columns
        # columns = [string("new_field"), integer("count")]
        # sql = Schema.add_columns("table_name", columns)
        # sql = Schema.add_columns("table_name", columns, after="existing_field")
        
        sql = """
        -- Your SQL here
        """
        self.execute_sql(sql)
    
    def down(self):
        # Example: Drop table
        # sql = Schema.drop_table("table_name")
        
        # Example: Drop columns
        # sql = Schema.drop_columns("table_name", ["field1", "field2"])
        
        sql = """
        -- Your rollback SQL here
        """
        self.execute_sql(sql)
'''
    
    filepath = f"database/migrations/{filename}"
    with open(filepath, 'w') as f:
        f.write(template)
    
    print(f"\033[92mMigration created: {filepath}\033[0m")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\033[93mUsage: ./artisan make:migration <migration_name>\033[0m")
        sys.exit(1)
    
    migration_name = sys.argv[1]
    create_migration(migration_name)