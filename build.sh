#!/usr/bin/env bash
set -o errexit

if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

uv sync --locked
uv run python manage.py collectstatic --no-input
uv run python manage.py migrate
