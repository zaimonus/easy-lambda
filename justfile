# List available recipes
default:
    @just --list

# Install dependencies and pre-commit hooks
install: install-deps install-hooks

# Sync project and dev dependencies with uv
install-deps:
    uv sync --group dev

# Install pre-commit git hooks
install-hooks:
    uv run pre-commit install

# Run the test suite
test:
    uv run pytest

# Run the test suite with coverage
coverage:
    uv run pytest --cov=easy_lambda --cov-report=term-missing

# Check for lint errors
lint:
    uv run ruff check .

# Fix lint issues automatically
fix:
    uv run ruff check --fix .

# Format code
format:
    uv run ruff format .

# Check formatting without modifying files
format-check:
    uv run ruff format --check .

# Run static type checking
typecheck:
    uv run ty check

# Run lint, format check, typecheck, and tests
check: lint format-check typecheck test
    @echo "All checks passed."

# Build source and wheel distributions
build:
    uv build

# Run all pre-commit hooks on all files
pre-commit:
    uv run pre-commit run --all-files

# Remove caches and build artifacts
clean:
    rm -rf .pytest_cache .ruff_cache .mypy_cache .ty_cache .coverage htmlcov dist build *.egg-info
    find . -type d -name __pycache__ -prune -exec rm -rf {} +
