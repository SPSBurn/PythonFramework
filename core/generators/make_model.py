import sys
from sqlalchemy import text, inspect
from config.database import engine

def get_table_info(table_name):
    with engine.connect() as conn:
        # Get column info
        result = conn.execute(text(f"DESCRIBE {table_name}"))
        columns = result.fetchall()
        
        # Get foreign keys
        result = conn.execute(text(f"""
            SELECT 
                COLUMN_NAME,
                REFERENCED_TABLE_NAME,
                REFERENCED_COLUMN_NAME
            FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE 
            WHERE TABLE_NAME = '{table_name}' 
            AND REFERENCED_TABLE_NAME IS NOT NULL
        """))
        foreign_keys = result.fetchall()
        
        return columns, foreign_keys

def python_type_mapping(mysql_type):
    type_map = {
        'int': 'Integer',
        'bigint': 'BigInteger', 
        'varchar': 'String',
        'text': 'Text',
        'boolean': 'Boolean',
        'tinyint': 'Boolean',
        'timestamp': 'DateTime',
        'datetime': 'DateTime',
        'date': 'Date',
        'decimal': 'Numeric',
        'float': 'Float'
    }
    
    mysql_type = mysql_type.lower()
    for key, value in type_map.items():
        if key in mysql_type:
            return value
    return 'String'

def generate_model(table_name):
    try:
        columns, foreign_keys = get_table_info(table_name)
        
        class_name = ''.join(word.capitalize() for word in table_name.split('_'))
        
        imports = ['from sqlalchemy import Column']
        column_types = set()
        
        model_content = f'''from sqlalchemy import Column'''
        
        # Generate columns
        column_definitions = []
        for col in columns:
            field_name = col[0]
            mysql_type = col[1]
            nullable = col[2] == 'YES'
            key = col[3]
            default = col[4]
            
            python_type = python_type_mapping(mysql_type)
            column_types.add(python_type)
            
            # Build column definition
            col_def = f'    {field_name} = Column('
            
            # Add type with length for String
            if python_type == 'String' and '(' in mysql_type:
                length = mysql_type.split('(')[1].split(')')[0]
                col_def += f'{python_type}({length})'
            else:
                col_def += python_type
            
            # Add constraints
            if key == 'PRI':
                col_def += ', primary_key=True'
            if key == 'UNI':
                col_def += ', unique=True'
            if not nullable:
                col_def += ', nullable=False'
            if default and default != 'NULL':
                if default == 'CURRENT_TIMESTAMP':
                    column_types.add('func')
                    col_def += ', default=func.now()'
                else:
                    col_def += f', default={repr(default)}'
            
            col_def += ')'
            column_definitions.append(col_def)
        
        # Update imports
        imports_str = f"from sqlalchemy import Column, {', '.join(sorted(column_types))}"
        if 'func' in column_types:
            imports_str += ', func'
        imports_str += '\nfrom config.database import Base'
        
        # Generate model
        model_template = f'''{imports_str}

class {class_name}(Base):
    __tablename__ = "{table_name}"
    
{chr(10).join(column_definitions)}
'''
        
        # Write to file
        filename = f"app/Models/{table_name.rstrip('s')}.py"
        with open(filename, 'w') as f:
            f.write(model_template)
        
        print(f"\033[92mModel created: {filename}\033[0m")
        
    except Exception as e:
        print(f"\033[91mError generating model: {e}\033[0m")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\033[93mUsage: ./artisan make:model <table_name>\033[0m")
        sys.exit(1)
    
    table_name = sys.argv[1]
    generate_model(table_name)