# Docker Lab 14 — Full Stack Application

## Tanjona

Manangana application misy services telo mifandray:

1. Nginx — web server sy reverse proxy.
2. Flask — backend API.
3. PostgreSQL — database.

Amin'ity lab ity dia mifandray mivantana amin'ny PostgreSQL ny Flask API. Afaka mampiditra sy maka records amin'ny alalan'ny HTTP API izy.

## Environment

- Ubuntu 24.04.5 LTS
- Docker Engine 29.1.3
- Docker Compose standalone 1.29.2 (`docker-compose`)
- Working directory: `~/docker-lab14`

**Fanamarihana:** Nampiasa ny baiko `docker-compose` satria tsy napetraka ny Compose V2 plugin tao amin'ity environment ity.

## 1. Project structure

```text
docker-lab14/
├── api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── nginx/
│   └── default.conf
└── docker-compose.yml
```

## 2. Flask API

Ny `api/app.py` dia mamorona Flask application misy endpoints efatra:

- `GET /` — mamerina hafatra momba ny API.
- `GET /health` — manamarina raha afaka mifandray amin'ny PostgreSQL ny API.
- `GET /students` — maka ny students rehetra ao amin'ny database.
- `POST /students` — mampiditra student vaovao.

Ny database connection dia alaina amin'ny environment variables:

- `DB_HOST=db`
- `DB_NAME=lab14db`
- `DB_USER=lab14user`
- `DB_PASSWORD=lab14pass`

Ny `DB_HOST=db` dia mampiasa ny anaran'ny Compose service ao amin'ny Docker network.

### `api/requirements.txt`

```text
flask==3.1.0
psycopg2-binary==2.9.10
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

Ny `nginx/default.conf` dia mihaino amin'ny port 80. Ny root path dia mamerina hafatra tsotra, ary ny `/api/` dia ampitaina any amin'ny Flask service.

```nginx
server {
    listen 80;

    location / {
        default_type text/plain;
        return 200 "Welcome to Docker Lab 14 - Full Stack Application!";
    }

    location /api/ {
        proxy_pass http://api:5000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 4. Docker Compose

Ny `docker-compose.yml` dia mamaritra ireo services, network, named volume ary PostgreSQL healthcheck.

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
      DB_HOST: db
      DB_NAME: lab14db
      DB_USER: lab14user
      DB_PASSWORD: lab14pass
    depends_on:
      db:
        condition: service_healthy
    networks:
      - app-network

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: lab14db
      POSTGRES_USER: lab14user
      POSTGRES_PASSWORD: lab14pass
    volumes:
      - postgres-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U lab14user -d lab14db"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks:
      - app-network

networks:
  app-network:
    driver: bridge

volumes:
  postgres-data:
```

### Hevi-dehibe

- **Nginx:** mamoaka ny application amin'ny host port `8080` ary mampita ny `/api/` any amin'ny API.
- **API:** Flask service namboarina avy amin'ny `api/Dockerfile`.
- **DB:** PostgreSQL 16 Alpine.
- **app-network:** mampifandray ireo services.
- **postgres-data:** mitahiry ny database data.
- **healthcheck:** mampiasa `pg_isready` hanamarinana fa vonona ny PostgreSQL.
- **depends_on: condition: service_healthy:** miandry ny DB ho healthy alohan'ny hanombohan'ny API.

## 5. Configuration sy startup

Nohamarinina aloha ny configuration:

```bash
docker-compose config
```

Avy eo natao build sy start:

```bash
docker-compose up -d --build
docker-compose ps
```

Voamarina fa mandeha avokoa ny containers telo:

- `docker-lab14_nginx_1` — Up, host port `8080`
- `docker-lab14_api_1` — Up, container port `5000`
- `docker-lab14_db_1` — Up (healthy), container port `5432`

## 6. Database table

Noforonina tao amin'ny PostgreSQL ny `students` table:

```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    course VARCHAR(100) NOT NULL
);
```

Nampiasaina ity baiko ity hidirana amin'ny database:

```bash
docker-compose exec db psql -U lab14user -d lab14db
```

## 7. API tests

### Health check

```bash
curl http://localhost:8080/api/health
```

Valiny voamarina:

```json
{"api":"healthy","database":"connected"}
```

### POST — mampiditra student

```bash
curl -X POST http://localhost:8080/api/students \
  -H "Content-Type: application/json" \
  -d '{"name":"Aloha","course":"Docker Full Stack"}'
```

Valiny voamarina:

```json
{"course":"Docker Full Stack","id":1,"name":"Aloha"}
```

### GET — maka students

```bash
curl http://localhost:8080/api/students
```

Valiny voamarina:

```json
[{"course":"Docker Full Stack","id":1,"name":"Aloha"}]
```

Ireo tests ireo dia nanaporofo fa afaka mampiditra sy maka data amin'ny PostgreSQL amin'ny alalan'ny Flask API ny client, ary mandalo amin'ny Nginx reverse proxy ny requests.

## 8. Data persistence test

Nesorina ireo containers sy network nefa tsy nofafana ny named volume:

```bash
docker-compose down
```

**Tsy nampiasaina ny `-v`**, satria hamafa ny named volume sy ny database data izany.

Naverina natomboka ny services:

```bash
docker-compose up -d
docker-compose ps
```

Natao indray ny GET request:

```bash
curl http://localhost:8080/api/students
```

Mbola niverina ilay record:

```json
[{"course":"Docker Full Stack","id":1,"name":"Aloha"}]
```

Izany dia manaporofo fa voatahiry tao amin'ny named volume `postgres-data` ny data na dia nesorina sy noforonina indray aza ny containers.

## Vokatra

**Vita sy voasedra ny Docker Lab 14 — Full Stack Application.**

- Nampifandray Nginx, Flask API ary PostgreSQL tamin'ny Docker Compose.
- Nampiasa Docker network sy service-name DNS.
- Nampiasa PostgreSQL healthcheck sy service dependency.
- Nanao database connection test tamin'ny API.
- Nanao POST sy GET requests tamin'ny alalan'ny Nginx.
- Nohamarinina fa maharitra ny data rehefa esorina sy averina noforonina ny containers.

## Fanamarihana momba ny production

- Ny `lab14pass` dia password ohatra ho an'ny lab ihany. Aza mampiasa azy amin'ny production.
- Aza commit-na ao amin'ny Git repository ny tena credentials; ampiasao secrets na fomba fitantanana credentials azo antoka.
- Ny Flask development server dia natao ho an'ny fanazaran-tena. Ho an'ny production dia ampiasao WSGI server toy ny Gunicorn.
- Ny healthcheck eto dia manamarina ny fahavononan'ny PostgreSQL, fa mbola mila error handling sy retry strategy tsara ny application tena izy.
