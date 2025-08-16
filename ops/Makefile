SHELL := /bin/bash

up:
docker compose -f deploy/docker-compose.yml up -d --build

down:
docker compose -f deploy/docker-compose.yml down

logs:
docker compose -f deploy/docker-compose.yml logs -f --tail=200

smoke:
curl -s http://localhost:8080/api/health | jq .

rec:
curl -s -X POST http://localhost:8080/api/recommendations \
  -H "Authorization: Bearer demo" -H "Content-Type: application/json" \
  -d "{\"symbol\":\"BTC/USDT\",\"side\":\"BUY\",\"entry\":65000,\"tp\":68000,\"sl\":64000,\"note\":\"Breakout\"}" | jq .

exec:
curl -s -X POST http://localhost:8080/api/execute \
  -H "Authorization: Bearer demo" -H "Content-Type: application/json" \
  -d "{\"symbol\":\"BTC/USDT\",\"side\":\"BUY\",\"size_usdt\":100}" | jq .
