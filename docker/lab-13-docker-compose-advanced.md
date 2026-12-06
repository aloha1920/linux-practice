# Docker Lab 13 — Docker Compose Advanced

## Tanjona

- Mampandeha application misy services maromaro amin'ny Docker Compose.
- Mampifandray Nginx reverse proxy amin'ny Flask API amin'ny Docker network.
- Mampandeha PostgreSQL miaraka amin'ny named volume.
- Mampiasa `depends_on`, environment variables, port mapping ary bind mount.
- Manamarina fa maharitra ny database data rehefa esorina sy averina foronina ny containers.

## Environment

- Ubuntu 24.04.5 LTS
- Docker Engine 29.1.3
- Docker Compose standalone 1.29.2 (`docker-compose`)
- Working directory: `~/docker-lab13`

**Fanamarihana:** Tsy nisy ny Compose V2 plugin tamin'ity environment ity, ka nampiasaina ny baiko `docker-compose` fa tsy `docker compose`.

## 1. Application structure

```text
docker-lab13/
├── api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── db/
├── nginx/
│   └── default.conf
└── docker-compose.yml
```

## 2. Flask API

### `api/app.py`

```python
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Docker Lab 13!",
        "service": "Backend API",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

### `api/requirements.txt`

```text
flask==3.1.0
```

### `api/Dockerfile`

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
```

## 3. Nginx reverse proxy

### `nginx/default.conf`

```nginx
server {
    listen 80;

    location / {
        default_type text/plain;
        return 200 "Welcome to Docker Lab 13 - Nginx Web Server!";
    }

    location /api/ {
        proxy_pass http://api:5000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Ny anaran'ny service Compose `api` no ampiasain'i Nginx ho hostname ao amin'ny Docker network.

## 4. Docker Compose

### `docker-compose.yml`

```yaml
services:
  nginx:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      - api
    networks:
      - app-network

  api:
    build: ./api
    expose:
      - "5000"
    environment:
      APP_ENV: production
    depends_on:
      - db
    networks:
      - app-network

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: lab13db
      POSTGRES_USER: lab13user
      POSTGRES_PASSWORD: lab13pass
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - app-network

networks:
  app-network:
    driver: bridge

volumes:
  postgres-data:
```

### Fanazavana

- **nginx:** mampiseho ny web response ary mampita ny `/api/` any amin'ny Flask API. Ny host port `8080` dia mifandray amin'ny container port `80`.
- **api:** image namboarina avy amin'ny `api/Dockerfile`, ary mihaino amin'ny port anatiny `5000`.
- **db:** PostgreSQL 16 Alpine, miaraka amin'ny database `lab13db`.
- **app-network:** bridge network iombonan'ireo services.
- **postgres-data:** named volume mitahiry ny PostgreSQL data.
- **depends_on:** mamaritra ny filaharan'ny fanombohana, fa tsy miantoka fa efa vonona handray connections ilay service miankina aminy.

**Zava-dehibe:** Amin'ity lab ity dia services telo no natomboka ary voasedra ny API sy ny PostgreSQL tsirairay. Mbola tsy nampidirina ao amin'ny Flask API ny database connection; tsy mbola mamaky na manoratra ao amin'ny PostgreSQL amin'ny alalan'ny API izy.

## 5. Manamarina sy mampandeha

Nohamarinina ny Compose configuration:

```bash
docker-compose config
```

Avy eo natao build sy start:

```bash
docker-compose up -d --build
docker-compose ps
```

Nasehon'ny `docker-compose ps` fa `Up` avokoa ny containers:

- `docker-lab13_nginx_1` — host port `8080`
- `docker-lab13_api_1` — container port `5000`
- `docker-lab13_db_1` — container port `5432`

## 6. Web sy API tests

Nginx:

```bash
curl http://localhost:8080
```

Valiny:

```text
Welcome to Docker Lab 13 - Nginx Web Server!
```

Flask API amin'ny alalan'ny Nginx reverse proxy:

```bash
curl http://localhost:8080/api/
```

Valiny:

```json
{"message":"Welcome to Docker Lab 13!","service":"Backend API","status":"running"}
```

Health endpoint:

```bash
curl http://localhost:8080/api/health
```

Valiny:

```json
{"status":"healthy"}
```

## 7. PostgreSQL test

Niditra tao amin'ny database:

```bash
docker-compose exec db psql -U lab13user -d lab13db
```

Namorona table sy nampiditra record:

```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    course VARCHAR(100)
);

INSERT INTO students (name, course)
VALUES ('Aloha', 'Docker Advanced');

SELECT * FROM students;
```

Vokatra voamarina:

```text
 id | name  |     course
----+-------+-----------------
  1 | Aloha | Docker Advanced
(1 row)
```

## 8. Persistent volume test

Voasedra aloha ny data taorian'ny restart PostgreSQL:

```bash
docker-compose restart db
docker-compose exec db psql -U lab13user -d lab13db -c "SELECT * FROM students;"
```

Mbola hita ny record `Aloha`.

Avy eo nesorina ireo containers sy network, nefa tsy nampiasa `-v`:

```bash
docker-compose down
docker-compose up -d
docker-compose exec db psql -U lab13user -d lab13db -c "SELECT * FROM students;"
```

Mbola niverina ilay record:

```text
 id | name  |     course
----+-------+-----------------
  1 | Aloha | Docker Advanced
(1 row)
```

Izany no manaporofo fa nitahiry ny data ny named volume `postgres-data`, na dia nesorina sy noforonina indray aza ny containers.

## 9. Fanamarinana farany

```bash
docker-compose ps
curl http://localhost:8080/api/
```

Voamarina fa `Up` avokoa ireo services telo ary mbola mamaly ny API amin'ny alalan'ny Nginx.

## Vokatra

**Vita sy voasedra ny Docker Lab 13 — Docker Compose Advanced.**

- Nampandeha Nginx, Flask API ary PostgreSQL tamin'ny Compose.
- Nampifandray ny Nginx sy API tamin'ny Docker bridge network.
- Nampiasa bind mount read-only ho an'ny Nginx configuration.
- Nampiasa named volume ho an'ny PostgreSQL.
- Nanao HTTP, API, health ary database tests.
- Nohamarinina fa maharitra ny database data rehefa restart-na sy rehefa averina foronina ireo containers.

## Fanamarihana momba ny fiarovana sy production

- Ny `POSTGRES_PASSWORD` eto dia ohatra ho an'ny lab ihany. Aza mampiasa password tsotra toy izany amin'ny production.
- Aza commit-na ao amin'ny GitHub ny tena credentials. Ampiasao secrets na environment file voaaro araka ny filàna.
- Ny `depends_on` dia tsy health check; amin'ny application tena izy dia ampio PostgreSQL healthcheck sy retry logic amin'ny API.
- Ny Flask development server dia natao ho an'ny fanazaran-tena. Ho an'ny production dia ampiasao WSGI server toy ny Gunicorn.
- Mbola tsy mifandray amin'ny database ny Flask API amin'ity version-n'ny lab ity.
