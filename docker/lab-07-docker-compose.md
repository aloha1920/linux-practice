# Docker Lab 07 – Docker Compose

## 1. Tanjona

Hianatra mampiasa Docker Compose hitantanana services maromaro amin'ny alalan'ny fichier YAML iray. Amin'ity lab ity dia nampandeha Nginx sy Redis tao anatin'ny Docker Compose project iray.

## 2. Environment sy Prerequisites

- OS: Ubuntu 24.04.5 LTS
- Docker Engine: 29.1.3
- Docker Compose: 2.40.3
- Docker daemon: mandeha tsara

Fanamarinana:

```bash
docker version
docker compose version
```

### Fametrahana Docker Compose V2

Tsy hita tao amin'ny APT repositories ny `docker-compose-plugin` tamin'ity environment ity. Ny package V2 hita tao amin'ny Ubuntu repository no napetraka:

```bash
apt update
apt-cache search docker-compose
apt install docker-compose-v2 -y
docker compose version
```

Vokatra voamarina: Docker Compose version `2.40.3+ds1-0ubuntu1~24.04.1`.

## 3. Famoronana ny Lab Directory

```bash
mkdir -p ~/docker-lab07
cd ~/docker-lab07
```

Toerana nampiasaina: `/root/docker-lab07`.

## 4. Famoronana ny compose.yaml

Noforonina ny fichier `compose.yaml` misy services roa:

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"

  redis:
    image: redis:alpine
```

Fanazavana:
- `services`: mamaritra ireo services tantanan'ny Compose.
- `web`: mampiasa ny image `nginx:alpine`.
- `8080:80`: mampifandray ny port 8080 amin'ny host amin'ny port 80 ao amin'ny Nginx container.
- `redis`: mampiasa ny image `redis:alpine`.
- Tsy navoaka tamin'ny host ny port 6379; azon'ny services ao amin'ny Compose network idirana ihany izy.

## 5. Fanamarinana ny Compose Configuration

```bash
docker compose config
```

Vokatra voamarina:
- Voavaky tsara ny fichier YAML.
- Noforonin'ny Compose ho azy ny network `docker-lab07_default`.
- Voafaritra ny port mapping `8080:80` ho an'ny Nginx.

## 6. Fampandehanana ny Services

```bash
docker compose up -d
docker compose ps
```

Vokatra voamarina:
- `docker-lab07-web-1`: Up, port `8080->80/tcp`.
- `docker-lab07-redis-1`: Up.
- Notsintonina soa aman-tsara ny images `nginx:alpine` sy `redis:alpine`.
- Noforonina ny network `docker-lab07_default`.

## 7. Fitsapana ny Nginx

```bash
curl http://localhost:8080
```

Vokatra: nahazo ny pejy default Nginx misy ny soratra `Welcome to nginx!`.

Voaporofo fa mandeha ny Nginx ary miasa ny port mapping `8080:80`.

## 8. Fitsapana ny Redis

```bash
docker compose exec redis redis-cli ping
```

Vokatra:

```text
PONG
```

Voaporofo fa mamaly ny Redis server.

## 9. Fitsapana ny Fifandraisan'ny Services

Notsapaina avy tao amin'ny web container ny fifandraisana amin'ny Redis amin'ny alalan'ny service name:

```bash
docker compose exec web sh -c "nc -z -w 3 redis 6379 && echo 'Redis connection successful'"
```

Vokatra:

```text
Redis connection successful
```

Voaporofo fa:
- Voavaha ny DNS name `redis` tao amin'ny Compose network.
- Azo tratrarina avy amin'ny web container ny Redis amin'ny port 6379.
- Afaka mifandray ireo services ao amin'ny network iray.

## 10. Fanamarinana ny Network sy Logs

```bash
docker network ls
docker compose logs --tail=20
```

Vokatra voamarina:
- Misy ny `docker-lab07_default` ary `bridge` no driver.
- Nginx: configuration complete ary ready for start up.
- Redis: server initialized ary ready to accept connections.

Fanamarihana: nisy fitsapana HTTP `wget` nalefa tany amin'ny port Redis. Tsy HTTP service ny Redis, ka niteraka hafatra fiarovana tao amin'ny logs izany. Ny fitsapana marina ny fifandraisana amin'ny port dia ilay `nc -z` etsy ambony.

Nampitandrina koa ny Redis fa tsy misy authentication. Azo ekena amin'ity fanazaran-tena eo an-toerana sy voafetra ity izany, fa **tsy tokony hampiasaina amin'ny production** ny Redis tsy misy authentication sy fiarovana mifanaraka amin'ny tontolo iasana.

## 11. Fanadiovana (Cleanup)

```bash
docker compose down
docker compose ps -a
```

Vokatra voamarina:
- Nesorina ny `docker-lab07-web-1`.
- Nesorina ny `docker-lab07-redis-1`.
- Nesorina ny network `docker-lab07_default`.
- Foana ny lisitry ny containers an'ity Compose project ity.
- Tsy nampiasaina ny `-v`; tsy nisy volume nesorina.

## 12. Fehin-kevitra

Vita sy voasedra ny Docker Lab 07 – Docker Compose. Voaporofo fa afaka mamaritra sy mitantana services maromaro amin'ny fichier `compose.yaml` iray ny Docker Compose. Nahomby ny Nginx HTTP test, ny Redis PING test, ary ny fifandraisan'ny web service amin'ny Redis tamin'ny alalan'ny service name tao amin'ny Compose network.

**Status: PASSED**

**Environment:** Ubuntu 24.04.5 LTS, Docker Engine 29.1.3, Docker Compose 2.40.3.
