.PHONY: help install migrate run test

help:
	@echo "Available commands:"
	@echo "  make install   - Install dependencies"
	@echo "  make migrate   - Run migrations"
	@echo "  make run       - Run development server"
	@echo "  make test      - Run tests"
	@echo "  make shell     - Open Django shell"
	@echo "  make clean     - Clean up temporary files"

install:
	poetry install

go-to-project-dir:
	cd service

migrate:
	python manage.py migrate

run:
	python manage.py runserver

test:
	python manage.py test