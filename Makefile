.PHONY: install vd-games build package-install

install:
	uv sync

vd-games:
	uv run vd-games

build:
	uv build

package-install:
	uv tool install dist/*.whl
