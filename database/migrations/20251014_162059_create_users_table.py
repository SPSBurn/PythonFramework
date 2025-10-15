from core.database.migration_base import Migration
from core.database.schema_builder import Schema, id, string, timestamp

class CreateUsersTable(Migration):
    def __init__(self):
        super().__init__("create_users_table")
    
    def up(self):
        columns = [
            id(),
            string("name", nullable=False),
            string("email", unique=True, nullable=False),
            string("password", nullable=False),
            timestamp("created_at", default="CURRENT_TIMESTAMP"),
            timestamp("updated_at", default="CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP")
        ]
        sql = Schema.create_table("users", columns)
        self.execute_sql(sql)
    
    def down(self):
        sql = Schema.drop_table("users")
        self.execute_sql(sql)