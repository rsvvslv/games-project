.PHONY: install vd-games build package-install lint reinstall

install:
	uv sync

vd-games:
	uv run vd-games

build:
	uv build

package-install:
	uv tool install dist/*.whl

lint:
	uv run ruff check VD_games

reinstall:
	uv tool install --force dist/*.whl
