run:
	uv run $(name)

fmt:
	uv format
	uvx isort .
