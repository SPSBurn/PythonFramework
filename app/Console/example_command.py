from core.console.base_command import BaseCommand
import time

class ExampleCommand(BaseCommand):
    def __init__(self):
        super().__init__("example", "Example command for demonstration")
    
    def handle(self, *args):
        print("Processing data...")
        time.sleep(2)  # Simulate work
        print("Data processed successfully!")
        
        if args:
            print(f"Processing with arguments: {args}")
        
        print("Sending notifications...")
        time.sleep(1)  # Simulate work
        print("Notifications sent!")