from abc import ABC, abstractmethod
from sqlalchemy import text
from config.database import engine

class Migration(ABC):
    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def up(self):
        pass
    
    @abstractmethod
    def down(self):
        pass
    
    def execute_sql(self, sql: str):
        with engine.connect() as conn:
            conn.execute(text(sql))
            conn.commit()