FROM python:3.13-slim
RUN pip install --no-cache-dir uv
WORKDIR /srv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY tool_library tool_library
CMD ["uv", "run", "--no-sync", "uvicorn", "tool_library.main:app", "--host", "0.0.0.0", "--port", "8000"]
