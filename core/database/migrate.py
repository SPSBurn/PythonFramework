import os
import sys
import importlib.util
from datetime import datetime
from sqlalchemy import text
from config.database import engine

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    END = '\033[0m'

class MigrationRunner:
    def __init__(self):
        self.migrations_dir = "database/migrations"
        self.migrations_table = "migrations"
        self._create_migrations_table()
    
    def _create_migrations_table(self):
        sql = f"""
        CREATE TABLE IF NOT EXISTS {self.migrations_table} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            migration VARCHAR(255) NOT NULL,
            batch INT NOT NULL,
            executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        with engine.connect() as conn:
            conn.execute(text(sql))
            conn.commit()
    
    def _get_executed_migrations(self):
        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT migration FROM {self.migrations_table}"))
            return [row[0] for row in result]
    
    def _get_migration_files(self):
        files = []
        for file in os.listdir(self.migrations_dir):
            if file.endswith('.py') and file != '__init__.py' and file != 'migration_base.py' and file != 'schema_builder.py':
                files.append(file)
        return sorted(files)
    
    def _load_migration(self, filename):
        filepath = os.path.join(self.migrations_dir, filename)
        spec = importlib.util.spec_from_file_location("migration", filepath)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and hasattr(attr, 'up') and hasattr(attr, 'down'):
                return attr()
        return None
    
    def migrate(self):
        executed = self._get_executed_migrations()
        files = self._get_migration_files()
        batch = self._get_next_batch()
        
        migrated_count = 0
        for file in files:
            migration_name = file.replace('.py', '')
            if migration_name not in executed:
                print(f"{Colors.YELLOW}Running migration: {migration_name}{Colors.END}")
                migration = self._load_migration(file)
                if migration:
                    migration.up()
                    self._record_migration(migration_name, batch)
                    print(f"{Colors.GREEN}Migration {migration_name} completed{Colors.END}")
                    migrated_count += 1
        
        if migrated_count == 0:
            print(f"{Colors.BLUE}Nothing to migrate{Colors.END}")
    
    def rollback(self):
        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT migration, batch FROM {self.migrations_table} ORDER BY id DESC LIMIT 1"))
            row = result.fetchone()
            if not row:
                print(f"{Colors.BLUE}Nothing to rollback{Colors.END}")
                return
            
            last_batch = row[1]
            result = conn.execute(text(f"SELECT migration FROM {self.migrations_table} WHERE batch = {last_batch} ORDER BY id DESC"))
            migrations_to_rollback = [row[0] for row in result]
        
        for migration_name in migrations_to_rollback:
            print(f"{Colors.YELLOW}Rolling back migration: {migration_name}{Colors.END}")
            migration = self._load_migration(f"{migration_name}.py")
            if migration:
                migration.down()
                with engine.connect() as conn:
                    conn.execute(text(f"DELETE FROM {self.migrations_table} WHERE migration = '{migration_name}'"))
                    conn.commit()
                print(f"{Colors.RED}Migration {migration_name} rolled back{Colors.END}")
    
    def _get_next_batch(self):
        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT MAX(batch) FROM {self.migrations_table}"))
            max_batch = result.fetchone()[0]
            return (max_batch or 0) + 1
    
    def _record_migration(self, migration_name, batch):
        with engine.connect() as conn:
            conn.execute(text(f"INSERT INTO {self.migrations_table} (migration, batch) VALUES ('{migration_name}', {batch})"))
            conn.commit()

if __name__ == "__main__":
    runner = MigrationRunner()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == "rollback":
            runner.rollback()
        else:
            runner.migrate()
    else:
        runner.migrate()