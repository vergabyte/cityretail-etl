all:
	docker-compose down -v --remove-orphans
	docker-compose build
	docker-compose up -d db
	docker-compose run --rm etl python -m src.main

force:
	docker-compose run --rm etl python -m src.main --force

clean:
	docker-compose down -v --remove-orphans

rebuild:
	docker-compose build --no-cache

dangerous-reset:
	docker system prune -af --volumes