from core.database.migration_base import Migration
from core.database.schema_builder import Schema, string, integer, boolean

class AddFieldsToUsersTable(Migration):
    def __init__(self):
        super().__init__("add_fields_to_users_table")
    
    def up(self):
        columns = [
            string("phone", length=20),
            integer("age"),
            boolean("is_active", default=True)
        ]
        sql = Schema.add_columns("users", columns, after="password")
        self.execute_sql(sql)
    
    def down(self):
        sql = Schema.drop_columns("users", ["phone", "age", "is_active"])
        self.execute_sql(sql)
