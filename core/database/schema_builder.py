class Column:
    def __init__(self, name, type_name, **options):
        self.name = name
        self.type_name = type_name
        self.nullable = options.get('nullable', True)
        self.default = options.get('default')
        self.unique = options.get('unique', False)
        self.primary = options.get('primary', False)
        self.auto_increment = options.get('auto_increment', False)
    
    def to_sql(self):
        sql = f"{self.name} {self.type_name}"
        if self.auto_increment:
            sql += " AUTO_INCREMENT"
        if self.primary:
            sql += " PRIMARY KEY"
        if not self.nullable:
            sql += " NOT NULL"
        if self.unique and not self.primary:
            sql += " UNIQUE"
        if self.default is not None:
            if isinstance(self.default, str) and "CURRENT_TIMESTAMP" in self.default:
                sql += f" DEFAULT {self.default}"
            elif isinstance(self.default, str):
                sql += f" DEFAULT '{self.default}'"
            elif isinstance(self.default, bool):
                sql += f" DEFAULT {'TRUE' if self.default else 'FALSE'}"
            else:
                sql += f" DEFAULT {self.default}"
        return sql

class Schema:
    @staticmethod
    def create_table(table_name, columns):
        column_definitions = [col.to_sql() for col in columns]
        return f"CREATE TABLE {table_name} ({', '.join(column_definitions)});"
    
    @staticmethod
    def add_columns(table_name, columns, after=None):
        if after:
            column_definitions = [f"ADD COLUMN {col.to_sql()} AFTER {after}" for col in columns]
        else:
            column_definitions = [f"ADD COLUMN {col.to_sql()}" for col in columns]
        return f"ALTER TABLE {table_name} {', '.join(column_definitions)};"
    
    @staticmethod
    def drop_columns(table_name, column_names):
        drop_definitions = [f"DROP COLUMN {name}" for name in column_names]
        return f"ALTER TABLE {table_name} {', '.join(drop_definitions)};"
    
    @staticmethod
    def drop_table(table_name):
        return f"DROP TABLE IF EXISTS {table_name};"

# Helper functions
def integer(name, **options):
    return Column(name, "INT", **options)

def string(name, length=255, **options):
    return Column(name, f"VARCHAR({length})", **options)

def boolean(name, **options):
    return Column(name, "BOOLEAN", **options)

def timestamp(name, **options):
    return Column(name, "TIMESTAMP", **options)

def id():
    return Column("id", "INT", primary=True, auto_increment=True)