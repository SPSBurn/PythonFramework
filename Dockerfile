ARG DOCKER_REGISTRY
ARG PIP_INDEX_URL=https://pypi.org/simple/
ARG PIP_TRUSTED_HOST=
FROM ${DOCKER_REGISTRY}python:3.11-slim-bookworm

WORKDIR /app

COPY requirements.txt .
ARG PIP_INDEX_URL
ARG PIP_TRUSTED_HOST
RUN if [ -n "$PIP_TRUSTED_HOST" ]; then \
        pip install --no-cache-dir -i "$PIP_INDEX_URL" --trusted-host "$PIP_TRUSTED_HOST" -r requirements.txt; \
    else \
        pip install --no-cache-dir -i "$PIP_INDEX_URL" -r requirements.txt; \
    fi

COPY . .
RUN chmod +x artisan.py
RUN chmod +x entrypoint.sh

CMD ["python", "artisan.py", "help"]