# Docker Lab 08 — Dockerfile & Image Building

## Tanjona

- Mamorona Dockerfile tsotra.
- Manamboatra Docker image avy amin'ny Dockerfile.
- Mampandeha container avy amin'ilay image.
- Mitsapa Nginx sy manamarina ny permissions an'ny rakitra ao anaty image.
- Mahafantatra ny fomba fanamboarana indray ny image sy ny container rehefa misy fanovana.

## Tontolo nampiasaina

- Linux environment: Ubuntu 24.04.5 LTS
- Docker Engine: 29.1.3
- Base image: `nginx:alpine`
- Dossier niasana: `/root/docker-lab08`

## 1. Namorona ny Dockerfile

Nampidirina tao amin'ny dossier `docker-lab08` ity votoaty ity:

```dockerfile
FROM nginx:alpine

COPY index.html /usr/share/nginx/html/index.html

EXPOSE 80
```

Fanazavana:
- `FROM nginx:alpine`: mampiasa ny Nginx Alpine ho base image.
- `COPY`: mandika ny pejy HTML ao amin'ny web root an'ny Nginx.
- `EXPOSE 80`: manambara fa port 80 no ampiasain'ny service ao anaty container. Tsy izy irery no mamoaka port amin'ny host.

## 2. Namorona ny pejy HTML

Ny rakitra `index.html`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Docker Lab 08</title>
</head>
<body>
    <h1>Salama Docker!</h1>
    <p>Namboarina tamin'ny Dockerfile ity pejy ity.</p>
</body>
</html>
```

## 3. Nanangana ny image

```bash
docker build -t my-nginx-lab08 .
```

Nahomby ny build ary noforonina ny image `my-nginx-lab08:latest`.

Nohamarinina tamin'ny:

```bash
docker images
```

## 4. Nampandeha container

```bash
docker run -d --name nginx-lab08 -p 8081:80 my-nginx-lab08
docker ps
```

Ny port mapping dia `8081:80`: port 8081 amin'ny host no mifandray amin'ny port 80 ao anaty container.

## 5. Olana hita: HTTP 403 Forbidden

Ny fitsapana voalohany:

```bash
curl http://localhost:8081
```

dia namerina `403 Forbidden`.

Rehefa nojerena ny rakitra tao anaty container:

```bash
docker exec nginx-lab08 ls -la /usr/share/nginx/html
```

dia hita fa `-rw-------` ny permission an'ny `index.html`. Midika izany fa root ihany no afaka mamaky azy, ka tsy afaka namaky ilay pejy ny Nginx worker.

## 6. Fanamboarana ny permissions

Novaina ny Dockerfile ka nampiasa `--chmod=644` tao amin'ny COPY:

```dockerfile
FROM nginx:alpine

COPY --chmod=644 index.html /usr/share/nginx/html/index.html

EXPOSE 80
```

Avy eo naverina natao build ilay image:

```bash
docker build -t my-nginx-lab08 .
```

**Zava-dehibe:** rehefa manao build image vaovao dia tsy miova ho azy ny container efa noforonina tamin'ilay image taloha. Noho izany dia nesorina ilay container taloha ary noforonina indray.

```bash
docker stop nginx-lab08
docker rm nginx-lab08
docker run -d --name nginx-lab08 -p 8081:80 my-nginx-lab08
```

## 7. Fitsapana farany

Naverina notsapaina:

```bash
curl http://localhost:8081
```

Nahazo ny HTML namboarina isika, anisan'izany ny:

- `Salama Docker!`
- `Namboarina tamin'ny Dockerfile ity pejy ity.`

Nohamarinina koa ny permission:

```bash
docker exec nginx-lab08 ls -l /usr/share/nginx/html/index.html
```

Vokatra:

```text
-rw-r--r-- 1 root root 178 ... /usr/share/nginx/html/index.html
```

Midika izany fa `644` ny permission ary afaka mamaky ilay rakitra ny Nginx.

## 8. Cleanup

Najanona sy nesorina ny container:

```bash
docker stop nginx-lab08
docker rm nginx-lab08
```

Nohamarinina tamin'ny:

```bash
docker ps -a
docker images
```

Tsy nisy container tavela, fa mbola voatahiry ny image `my-nginx-lab08:latest` sy ny base image `nginx:alpine`.

## Zavatra nianarana

1. Ny Dockerfile no mamaritra ny dingana hanamboarana image.
2. Ny `docker build -t NAME .` dia manangana image amin'ny build context ao amin'ny dossier ankehitriny.
3. Ny `docker run -p HOST:CONTAINER` no mampifandray port amin'ny host sy container.
4. Ny `EXPOSE` dia fanambarana momba ny port, fa tsy port publishing.
5. Zava-dehibe ny file permissions rehefa mandika rakitra ao anaty image.
6. Ny `COPY --chmod=644` dia manome read permission ho an'ny rehetra ary write permission ho an'ny owner.
7. Rehefa manavao image dia mila averina foronina ny container raha tiana hampiasa ilay image vaovao.

## Sata

**Vita sy voasedra.** Naverina nahomby ny HTTP test rehefa voahitsy ny permissions, ary nesorina ny container tamin'ny faran'ny lab.
