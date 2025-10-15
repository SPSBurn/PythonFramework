#!/usr/bin/env python3
import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='urllib3')

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.database.migrate import MigrationRunner
from core.generators.make_migration import create_migration
from core.generators.make_model import generate_model
from core.generators.make_command import create_command
from core.console.command_registry import CommandRegistry
import importlib.util

def show_help():
    registry = CommandRegistry()
    
    print("\033[94mBuilt-in commands:\033[0m")
    print("  migrate              Run pending migrations")
    print("  migrate:rollback     Rollback last migration batch")
    print("  make:migration <name> Create new migration")
    print("  make:model <table>   Generate model from existing table")
    print("  make:command <name> [signature] Create new console command")
    print("  help                 Show this help")
    
    custom_commands = registry.get_all_commands()
    if custom_commands:
        print("\n\033[94mCustom commands:\033[0m")
        for signature, command in custom_commands.items():
            desc = getattr(command, 'description', '')
            print(f"  {signature:<20} {desc}")

def run_custom_command(signature, args):
    registry = CommandRegistry()
    command = registry.get_command(signature)
    
    if command:
        command.run(args)
    else:
        print(f"\033[91mCommand '{signature}' not found\033[0m")
        print("\033[93mRun './artisan help' to see available commands\033[0m")

def main():
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1]
    runner = MigrationRunner()
    
    if command == "migrate":
        runner.migrate()
    elif command == "migrate:rollback":
        runner.rollback()
    elif command == "make:migration":
        if len(sys.argv) < 3:
            print("\033[93mUsage: ./artisan make:migration <migration_name>\033[0m")
            return
        migration_name = sys.argv[2]
        create_migration(migration_name)
    elif command == "make:model":
        if len(sys.argv) < 3:
            print("\033[93mUsage: ./artisan make:model <table_name>\033[0m")
            return
        table_name = sys.argv[2]
        generate_model(table_name)
    elif command == "make:command":
        if len(sys.argv) < 3:
            print("\033[93mUsage: ./artisan make:command <command_name> [signature]\033[0m")
            return
        command_name = sys.argv[2]
        signature = sys.argv[3] if len(sys.argv) > 3 else None
        create_command(command_name, signature)
    elif command == "help":
        show_help()
    else:
        # Try to run as custom command
        args = sys.argv[2:] if len(sys.argv) > 2 else []
        run_custom_command(command, args)

if __name__ == "__main__":
    main()