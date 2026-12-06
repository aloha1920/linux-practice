# Docker Lab 12 — Docker Hub: Advanced Image Management

## Tanjona

- Manisy tags maromaro amin'ny Docker image iray.
- Mandefa (push) image versions any amin'ny Docker Hub.
- Misintona (pull) image avy amin'ny Docker Hub.
- Manamarina fa azo ampiasaina amin'ny container vaovao ilay image nalaina.

## Environment

- Docker Engine 29.1.3
- Docker Hub repository: `aloha1920/my-nginx`
- Image niandohana: `lab11-nginx:v7`

## 1. Fanomanana ny image

Naverina natsangana ny image Lab 11 taorian'ny reset-n'ny environment. Ireto ny rakitra nampiasaina.

### `index.html`

```html
<h1>Welcome to Docker Lab 11!</h1>
<p>Dockerfile Best Practices</p>
```

### `Dockerfile`

```dockerfile
FROM nginxinc/nginx-unprivileged:alpine@sha256:b5047b9b76845eac124358373c6852377c52e4b05834a47647e955dd91cb8f1e

LABEL maintainer="aloha1920" version="1.0" description="Docker Lab 11 Best Practices"

EXPOSE 8080

WORKDIR /usr/share/nginx/html

COPY index.html .
```

### `.dockerignore`

```
.git
.gitignore
*.log
*.tmp
.env
```

Build:

```bash
chmod 644 index.html
docker build -t lab11-nginx:v7 .
```

Vita soa aman-tsara ny build. Image ID: `bcdba17d46f7` (prefix).

## 2. Manisy tags ho an'ny Docker Hub

```bash
docker tag lab11-nginx:v7 aloha1920/my-nginx:v1
docker tag lab11-nginx:v7 aloha1920/my-nginx:v2
docker images
```

Nohamarinin'ny `docker images` fa mitovy Image ID (`bcdba17d46f7`) ny tags `v1`, `v2` ary `lab11-nginx:v7`. Tags roa manondro image iray ihany ireo, fa tsy builds samihafa.

## 3. Login sy push

Nampiasaina ny:

```bash
docker login
```

Nahomby ny web-based device authentication ary niverina ny `Login Succeeded`.

Avy eo:

```bash
docker push aloha1920/my-nginx:v1
docker push aloha1920/my-nginx:v2
```

Samy tafakatra soa aman-tsara ireo tags roa ireo.

- `v1` digest: `sha256:576c777b15b5c74c4b0be0bc3e1050bcc192e97767b73d58f9a9780cce666b05`
- `v2` digest: `sha256:576c777b15b5c74c4b0be0bc3e1050bcc192e97767b73d58f9a9780cce666b05`

Rehefa nanao push ny `v2`, dia niseho ny `Layer already exists` satria efa tao amin'ny registry ireo layers avy amin'ny push `v1`.

## 4. Pull sy test

Nesorina teo an-toerana ny tags remote, avy eo nosintonina indray ny `v1`:

```bash
docker rmi aloha1920/my-nginx:v1 aloha1920/my-nginx:v2
docker pull aloha1920/my-nginx:v1
docker images
```

Nahomby ny pull ary niverina tao amin'ny local image list ny `aloha1920/my-nginx:v1`.

Natsangana ny test container:

```bash
docker run -d --name lab12-test -p 8080:8080 aloha1920/my-nginx:v1
curl http://localhost:8080
docker ps
```

Valin'ny HTTP test:

```html
<h1>Welcome to Docker Lab 11!</h1>
<p>Dockerfile Best Practices</p>
```

Hita tao amin'ny `docker ps` fa `Up` ny container `lab12-test`, ary nifandray tsara ny port `8080`.

## 5. Cleanup

```bash
docker rm -f lab12-test
docker ps -a
```

Voafafa ny test container ary tsy nisy container tavela tao amin'ny `docker ps -a`. Mbola voatahiry ao an-toerana ny image `aloha1920/my-nginx:v1`, ary mbola ao amin'ny Docker Hub ny tags `v1` sy `v2`.

## Vokatra

**Vita sy voasedra ny Docker Lab 12 — Docker Hub: Advanced Image Management.**

- Namboarina sy notag-na ny image.
- Navoaka tao amin'ny Docker Hub ny `v1` sy `v2`.
- Nohamarinina tao amin'ny Docker Hub fa hita ireo tags.
- Vita ny pull, container run ary HTTP test.
- Nodiovina ny test container.

Repository: [aloha1920/my-nginx](https://hub.docker.com/r/aloha1920/my-nginx)

## Fanamarihana momba ny fiarovana

Aza apetraka ao amin'ny GitHub ny Docker Hub password na access token. Nampiasa web-based login izahay. Nampitandrina ihany koa ny Docker fa voatahiry tsy voaaro amin'ny encryption ao amin'ny `/root/.docker/config.json` ny credentials; amin'ny fampiasana maharitra dia tsara ny manamboatra credential helper.
