.PHONY: help build up down ssh test clean logs shell

help:
 @echo "lab-harness Docker targets:"
 @echo " make build - Build Pi 5 image"
 @echo " make up - Start container"
 @echo " make down - Stop container"
 @echo " make ssh - SSH into container"
 @echo " make test - Run lab CLI in container"
 @echo " make clean - Remove container + volumes"
 @echo " make logs - Tail container logs"
 @echo " make shell - Bash shell in container"

build:
 docker compose -f docker/raspberry-pi-5/docker-compose.yml build

up:
 docker compose -f docker/raspberry-pi-5/docker-compose.yml up -d
 @echo "Waiting for container to be healthy..."
 @docker compose -f docker/raspberry-pi-5/docker-compose.yml ps --format "{{.Name}}: {{.Status}}"

down:
 docker compose -f docker/raspberry-pi-5/docker-compose.yml down

ssh:
 docker exec -it lab-pi5 bash

test:
 docker exec lab-pi5 python3 scripts/lab --version
 docker exec lab-pi5 python3 scripts/lab --check-safety
 docker exec lab-pi5 python3 scripts/lab --list-suites
 docker exec lab-pi5 python3 scripts/lab "verify pi5 gpio and i2c" --dry-run

clean:
 docker compose -f docker/raspberry-pi-5/docker-compose.yml down -v
 docker rmi lab-harness-pi5:latest || true

logs:
 docker logs -f lab-pi5

shell:
 docker exec -it lab-pi5 bash
