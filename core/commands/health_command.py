from core.console.base_command import BaseCommand
from config.database import engine
import sys

class HealthCommand(BaseCommand):
    signature = "health"
    description = "Check database connection health"

    def handle(self):
        try:
            with engine.connect() as connection:
                connection.execute("SELECT 1")
            sys.exit(0)
        except Exception:
            sys.exit(1)