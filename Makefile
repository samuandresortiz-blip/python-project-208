.PHONY: build setup render-start install collectstatic migrate

build:
	./build.sh

install:
	uv sync --locked

collectstatic:
	uv run python manage.py collectstatic --no-input

migrate:
	uv run python manage.py migrate

setup: install collectstatic migrate

render-start:
	gunicorn task_manager.wsgi
