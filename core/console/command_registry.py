import os
import importlib.util
from core.console.base_command import BaseCommand

class CommandRegistry:
    def __init__(self):
        self.commands = {}
        self._load_commands()
    
    def _load_commands(self):
        # Load user commands
        commands_dir = "app/Console"
        self._scan_directory(commands_dir)
        
        # Load core system commands
        core_commands_dir = "core/commands"
        self._scan_directory(core_commands_dir)
    
    def _scan_directory(self, directory):
        if not os.path.exists(directory):
            return
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isdir(item_path):
                self._scan_directory(item_path)
            elif item.endswith('.py') and item not in ['__init__.py']:
                self._load_command_from_file(item_path)
    
    def _load_command_from_file(self, filepath):
        try:
            spec = importlib.util.spec_from_file_location("command", filepath)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if isinstance(attr, type) and hasattr(attr, 'handle') and attr_name.endswith('Command') and attr != BaseCommand:
                    try:
                        command_instance = attr()
                        if hasattr(command_instance, 'signature'):
                            self.commands[command_instance.signature] = command_instance
                    except TypeError:
                        # Skip abstract classes
                        pass
                    break
        except Exception as e:
            print(f"\033[91mError loading command from {filepath}: {e}\033[0m")
    
    def get_command(self, signature):
        return self.commands.get(signature)
    
    def list_commands(self):
        return list(self.commands.keys())
    
    def get_all_commands(self):
        return self.commands