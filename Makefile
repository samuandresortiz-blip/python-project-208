.PHONY: build setup render-start install build-css collectstatic migrate

build:
	./build.sh

install:
	uv sync --locked

build-css:
	uv run python manage.py tailwind build --force

collectstatic:
	uv run python manage.py collectstatic --no-input

migrate:
	uv run python manage.py migrate

setup: install build-css collectstatic migrate

render-start:
	gunicorn task_manager.wsgi
