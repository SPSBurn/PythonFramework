import sys
from datetime import datetime

def create_command(name, signature=None):
    import os
    
    if not signature:
        signature = name
    
    # Handle directory structure
    if '/' in name:
        dir_path = '/'.join(name.split('/')[:-1])
        file_name = name.split('/')[-1]
        commands_dir = f"app/Console/{dir_path}"
        os.makedirs(commands_dir, exist_ok=True)
    else:
        file_name = name
        commands_dir = "app/Console"
    
    class_name = ''.join(word.capitalize() for word in file_name.split('_'))
    filename = f"{file_name}.py"
    
    template = f'''from core.console.base_command import BaseCommand

class {class_name}Command(BaseCommand):
    def __init__(self):
        super().__init__("{signature}", "Description for {signature} command")
    
    def handle(self, *args):
        # Your command logic here
        print(f"Hello from {signature} command!")
        
        if args:
            print(f"Arguments received: {{args}}")
        
        # Example: Add your business logic
        # self.process_data()
        # self.send_notifications()
        pass
'''
    
    filepath = f"{commands_dir}/{filename}"
    with open(filepath, 'w') as f:
        f.write(template)
    
    print(f"\033[92mCommand created: {filepath}\033[0m")
    print(f"\033[94mSignature: {signature}\033[0m")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\033[93mUsage: ./artisan make:command <command_name> [signature]\033[0m")
        sys.exit(1)
    
    command_name = sys.argv[1]
    signature = sys.argv[2] if len(sys.argv) > 2 else None
    create_command(command_name, signature)