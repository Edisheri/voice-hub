.PHONY: build run stop test 

build:
	docker-compose build

run:
	docker-compose up -d

stop:
	docker-compose down

logs:
	docker_compose logs -f

dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000