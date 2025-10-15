# Python Framework with Laravel-like Features

A Laravel-inspired Python framework with database migrations, console commands, and services built with SQLAlchemy.

## Features

- 🚀 Laravel-style migrations with Schema Builder
- 🎨 Colorful console output with progress bars
- 📦 Batch migration tracking
- ↩️ Rollback support
- 🏗️ Clean MVC-like project structure
- 🔧 Console commands with custom signatures
- 🌐 Service layer for external APIs
- 🎯 Model generation from existing tables
- 🐛 PyCharm debugging support

## Getting Started

### Clone the Repository

1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/yourusername/PythonFramework.git
   cd PythonFramework
   ```

### Installation

1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file with your database credentials and settings:
   ```bash
   # ==============================
   # Database Configuration
   # ==============================
   DB_HOST=127.0.0.1
   DB_PORT=3306
   DB_NAME=your_database
   DB_USER=root
   DB_PASSWORD=your_password

   # ==============================
   # Application Settings
   # ==============================
   DEBUG=True  # Set to False in production

   # ==============================
   # Logging
   # ==============================
   LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR, CRITICAL
   ```

3. For local development, you can use `.env.local` which will override `.env` values:
   ```bash
   cp .env .env.local
   # Edit .env.local with your local settings
   ```

## Usage

### Run Migrations
```bash
./artisan migrate
```

### Rollback Last Batch
```bash
./artisan migrate:rollback
```

### Create New Migration
```bash
./artisan make:migration create_posts_table
```

### Generate Model from Table
```bash
./artisan make:model users
```

### Create Console Command
```bash
./artisan make:command send_emails
./artisan make:command git_status "git:status"
```

### Run Custom Commands
```bash
./artisan example
./artisan git:status
./artisan user:create john@example.com
```

### Show Help
```bash
./artisan help
```

## Debugging in PyCharm

To debug your application in PyCharm:

1. **Create Debug Configuration:**
   - Run → Edit Configurations → "+" → Python
   - Name: "Debug Artisan"
   - Script path: `artisan.py`
   - Parameters: `nexus:test` (or any command you want to debug)
   - Working directory: project root

2. **Change Command for Debugging:**
   - Simply modify the "Parameters" field in the configuration
   - Or create multiple configurations for frequently used commands

3. **Start Debugging:**
   - Set breakpoints in your code
   - Run Debug (Shift+F9)

**Example Parameters:**
- `migrate` - Debug migrations
- `nexus:test` - Debug Nexus service
- `testModal` - Debug user creation command
- `make:migration create_posts` - Debug migration creation

## Schema Builder

### Create Table
```python
from core.migration_base import Migration
from core.schema_builder import Schema, id, string, integer, boolean, timestamp

class CreateUsersTable(Migration):
    def up(self):
        columns = [
            id(),
            string("name", nullable=False),
            string("email", unique=True, nullable=False),
            integer("age"),
            boolean("is_active", default=True),
            timestamp("created_at", default="CURRENT_TIMESTAMP")
        ]
        sql = Schema.create_table("users", columns)
        self.execute_sql(sql)
    
    def down(self):
        sql = Schema.drop_table("users")
        self.execute_sql(sql)
```

### Add Columns
```python
def up(self):
    columns = [
        string("phone", length=20),
        integer("age")
    ]
    sql = Schema.add_columns("users", columns, after="password")
    self.execute_sql(sql)
```

### Drop Columns
```python
def down(self):
    sql = Schema.drop_columns("users", ["phone", "age"])
    self.execute_sql(sql)
```

## Available Field Types

- `id()` - AUTO_INCREMENT PRIMARY KEY
- `string(name, length=255)` - VARCHAR
- `integer(name)` - INT
- `boolean(name)` - BOOLEAN
- `timestamp(name)` - TIMESTAMP

## Field Options

- `nullable=False` - NOT NULL
- `unique=True` - UNIQUE constraint
- `default=value` - DEFAULT value
- `after="field_name"` - Position for ALTER TABLE

## Project Structure

```
PythonProject/
├── core/                    # Framework core
│   ├── database/           # Database layer
│   │   ├── migration_base.py
│   │   ├── schema_builder.py
│   │   └── migrate.py
│   ├── console/            # Console commands
│   │   ├── base_command.py
│   │   └── command_registry.py
│   └── generators/         # Code generators
│       ├── make_migration.py
│       ├── make_model.py
│       └── make_command.py
├── config/
│   └── database.py         # Database configuration
├── app/
│   ├── Console/           # Console commands
│   └── Models/            # SQLAlchemy models
├── database/
│   └── migrations/        # Migration files
├── logs/                  # Log files
├── artisan.py            # Command handler
└── .env                  # Environment config
```