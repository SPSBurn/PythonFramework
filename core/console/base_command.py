from abc import ABC, abstractmethod
from datetime import datetime
import sys

class BaseCommand(ABC):
    def __init__(self, signature: str, description: str = ""):
        self.signature = signature
        self.description = description
        self.arguments = []
    
    def run(self, args=None):
        start_time = datetime.now()
        print(f"\033[94m[{start_time.strftime('%Y-%m-%d %H:%M:%S')}] Starting command: {self.signature}\033[0m")
        
        try:
            if args:
                self.handle(*args)
            else:
                self.handle()
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            print(f"\033[92m[{end_time.strftime('%Y-%m-%d %H:%M:%S')}] Command {self.signature} completed in {duration:.2f}s\033[0m")
        except Exception as e:
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            print(f"\033[91m[{end_time.strftime('%Y-%m-%d %H:%M:%S')}] Command {self.signature} failed after {duration:.2f}s: {e}\033[0m")
    
    @abstractmethod
    def handle(self, *args):
        pass