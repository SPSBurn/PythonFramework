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

### Prerequisites

This framework uses Docker for development and requires the [dev-stack](https://github.com/SPSBurn/dev-stack) for MySQL and Traefik services.

1. **Clone and start dev-stack:**
   ```bash
   git clone https://github.com/SPSBurn/dev-stack.git
   cd dev-stack
   docker-compose up -d
   ```

2. **Create database:**
   ```bash
   docker exec db_mysql mysql -u root -proot -e "CREATE DATABASE IF NOT EXISTS framework_db;"
   ```

3. **Verify services are running:**
   - MySQL: `localhost:3306`
   - Traefik Dashboard: `http://localhost:8080`

### Installation

#### Docker Development (Recommended)

1. **Start the development environment:**
   ```bash
   ./run up
   ```
   
   **What happens automatically:**
   - Container builds and starts
   - Waits for MySQL connection
   - Runs pending migrations
   - Health checks monitor status

2. **The framework is ready! Access via:**
   - Local commands: `./run artisan help`
   - Web interface: `http://python-framework.local`
   - Health status: `./run artisan health`

#### Local Development (Alternative)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure local database connection in `.env`**

## Configuration

### Docker Development

#### Corporate Environment (Nexus)

For corporate environments with Nexus registry, configure `.env` file:

```bash
# Docker Registry Configuration
DOCKER_REGISTRY=docker-nexus.company.ua/

# Python Package Index Configuration
PIP_INDEX_URL=https://nexus.company.ua/repository/pypi-group/simple
PIP_TRUSTED_HOST=nexus.company.ua
```

**What each parameter does:**
- `DOCKER_REGISTRY` - Corporate Docker registry for base images
- `PIP_INDEX_URL` - Corporate PyPI proxy for Python packages
- `PIP_TRUSTED_HOST` - Bypass SSL verification for corporate certificates

#### Public Environment

For development without corporate infrastructure, comment out or remove Nexus settings:

```bash
# DOCKER_REGISTRY=docker-nexus.company.ua/
# PIP_INDEX_URL=https://nexus.company.ua/repository/pypi-group/simple
# PIP_TRUSTED_HOST=nexus.company.ua
```

Framework will automatically fallback to:
- Docker Hub for base images
- PyPI.org for Python packages

### Local Development

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. **Create database first:**
   ```bash
   # For dev-stack MySQL
   docker exec db_mysql mysql -u root -proot -e "CREATE DATABASE IF NOT EXISTS your_database;"
   
   # For local MySQL
   mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS your_database;"
   ```

3. Edit the `.env` file with your database credentials and settings:
   ```bash
   # ==============================
   # Database Configuration
   # ==============================
   DB_HOST=127.0.0.1
   DB_PORT=3306
   DB_NAME=your_database
   DB_USER=root
   DB_PASSWORD=your_password
   USE_SQLITE=false  # Always use MySQL

   # ==============================
   # Application Settings
   # ==============================
   DEBUG=True  # Set to False in production

   # ==============================
   # Logging
   # ==============================
   LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR, CRITICAL
   ```

4. For local development, you can use `.env.local` which will override `.env` values:
   ```bash
   cp .env .env.local
   # Edit .env.local with your local settings
   ```

## Usage

### Development Helper Script

Use the `./run` script for all Docker operations:

```bash
# Start environment
./run up

# Stop environment  
./run down

# Build containers
./run build

# Shell access
./run shell

# Run artisan commands
./run artisan migrate
./run artisan make:migration create_posts_table
./run artisan make:model users

# View logs
./run logs

# Show help
./run help
```

### Artisan Commands

```bash
# Run migrations (auto-runs on container start)
./run artisan migrate

# Check database health
./run artisan health

# Rollback last batch
./run artisan migrate:rollback

# Create new migration
./run artisan make:migration create_posts_table

# Generate model from table
./run artisan make:model users

# Create console command
./run artisan make:command send_emails

# Run custom commands
./run artisan example
./run artisan user:create john@example.com

# Show help
./run artisan help
```

**Note:** Migrations run automatically when container starts, so manual `migrate` is usually not needed.

## Docker Features

### Automated Setup

The framework includes automated Docker setup with health checks and auto-migrations:

**Features:**
- 🔍 **Health Checks** - Automatic database connection monitoring
- 🚀 **Auto-Migrations** - Runs migrations automatically on startup
- ⏳ **Smart Waiting** - Waits for MySQL to be ready before starting
- 🔒 **Secure** - No hardcoded passwords in health checks

**Health Check Configuration:**
```yaml
healthcheck:
  test: ["CMD", "python", "artisan.py", "health"]
  interval: 30s
  timeout: 10s
  retries: 3
  start_period: 40s
```

**Startup Process:**
1. Container starts with `entrypoint.sh`
2. Waits for MySQL using `artisan health` command
3. Automatically runs pending migrations
4. Keeps container running

### Registry Configuration

The framework supports flexible Docker registry configuration through environment variables:

1. **Dockerfile Arguments:**
   ```dockerfile
   ARG DOCKER_REGISTRY
   ARG PIP_INDEX_URL=https://pypi.org/simple/
   ARG PIP_TRUSTED_HOST=
   FROM ${DOCKER_REGISTRY}python:3.11-slim
   ```

2. **Docker Compose Build Args:**
   ```yaml
   build:
     args:
       - DOCKER_REGISTRY=${DOCKER_REGISTRY:-}
       - PIP_INDEX_URL=${PIP_INDEX_URL:-https://pypi.org/simple/}
       - PIP_TRUSTED_HOST=${PIP_TRUSTED_HOST:-}
   ```

3. **Conditional pip Installation:**
   ```bash
   # With trusted host (corporate)
   pip install -i $PIP_INDEX_URL --trusted-host $PIP_TRUSTED_HOST -r requirements.txt
   
   # Without trusted host (public)
   pip install -i $PIP_INDEX_URL -r requirements.txt
   ```

### Environment Variables Priority

1. `.env.local` (highest priority)
2. `.env` 
3. `.env.example`
4. Default values in Dockerfile

### Switching Between Environments

**Corporate → Public:**
```bash
# Comment out in .env
# DOCKER_REGISTRY=docker-nexus.company.ua/
# PIP_INDEX_URL=https://nexus.company.ua/repository/pypi-group/simple
# PIP_TRUSTED_HOST=nexus.company.ua
```

**Public → Corporate:**
```bash
# Uncomment in .env
DOCKER_REGISTRY=docker-nexus.company.ua/
PIP_INDEX_URL=https://nexus.company.ua/repository/pypi-group/simple
PIP_TRUSTED_HOST=nexus.company.ua
```

## Development Stack Integration

This framework integrates with [dev-stack](https://github.com/SPSBurn/dev-stack) which provides:

- **MySQL Database** - Shared database service
- **Traefik Proxy** - Automatic HTTPS and routing
- **Network** - `app-network` for service communication

### Database Connection

The framework automatically connects to the dev-stack MySQL:
- **Host:** `db_mysql` (container name)
- **Port:** `3306`
- **Database:** `framework_db` (must be created manually)
- **User/Password:** `root/root`

**Important:** Create the database before running migrations:
```bash
docker exec db_mysql mysql -u root -proot -e "CREATE DATABASE IF NOT EXISTS framework_db;"
```

### Web Access

Traefik automatically routes traffic:
- **Local URL:** `http://python-framework.local`
- **Add to `/etc/hosts`:** `127.0.0.1 python-framework.local`

### Direct Docker Commands

```bash
# Manual container management
docker-compose up -d
docker-compose down
docker-compose logs -f app
docker-compose exec app bash

# Connect to shared MySQL
docker exec -it dev-stack_db_mysql_1 mysql -u root -proot framework_db
```

## Debugging in PyCharm

### Docker Debugging

1. **Settings → Project → Python Interpreter**
   - Add Interpreter → Docker Compose
   - Service: `app`

2. **Run Configuration:**
   - Type: Docker Compose
   - Service: `app`
   - Command: `python artisan.py migrate`

### Local Debugging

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
PythonFramework/
├── core/                    # Framework core
│   ├── commands/           # System commands (health, etc.)
│   │   ├── __init__.py
│   │   └── health_command.py
│   ├── console/            # Console framework
│   │   ├── base_command.py
│   │   └── command_registry.py
│   ├── database/           # Database layer
│   │   ├── migration_base.py
│   │   ├── schema_builder.py
│   │   └── migrate.py
│   └── generators/         # Code generators
│       ├── make_migration.py
│       ├── make_model.py
│       └── make_command.py
├── config/
│   └── database.py         # Database configuration
├── app/
│   ├── Console/           # User commands
│   │   ├── example_command.py
│   │   └── testModel.py
│   ├── Models/            # SQLAlchemy models
│   │   └── user.py
│   └── Services/          # Service layer
├── database/
│   └── migrations/        # Migration files
├── logs/                  # Log files
├── docker-compose.yml    # Docker configuration
├── Dockerfile           # Container definition
├── entrypoint.sh        # Container startup script
├── run                  # Development helper script
├── artisan             # Artisan shortcut
├── artisan.py          # Command handler
├── .env                # Environment config
├── .env.example        # Environment template
└── requirements.txt    # Python dependencies
```