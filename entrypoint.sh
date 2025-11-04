#!/bin/bash

# Wait for MySQL to be ready
echo "Waiting for MySQL to be ready..."
until python artisan.py health 2>/dev/null; do
    echo "MySQL is unavailable - sleeping"
    sleep 2
done

echo "MySQL is ready!"

# Run migrations automatically
echo "Running migrations..."
python artisan.py migrate

# Keep container running
tail -f /dev/null