# Run image for the todo-due-dates task: Python and pytest only.
# The methodology tools are added by the run images, not by the task.
FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir "pytest==8.*"

WORKDIR /app
