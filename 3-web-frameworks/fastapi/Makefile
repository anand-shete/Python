.PHONY: dev prod install

dev:
	@echo "Starting development server..."
	uv run uvicorn main:app --host localhost --port $${PORT:-3000} --reload --env-file .env

prod:
	@echo "Starting production server..."
	uv run uvicorn main:app --host 0.0.0.0 --port $${PORT:-3000}

install:
	uv sync