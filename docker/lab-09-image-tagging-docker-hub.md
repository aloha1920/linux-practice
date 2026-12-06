# Docker Lab 09 — Image Tagging & Docker Hub

## Tanjona

- Mahatakatra ny Docker image tags.
- Mamorona tag mifanaraka amin'ny Docker Hub repository.
- Miditra ao amin'ny Docker Hub amin'ny alalan'ny `docker login`.
- Mampakatra image amin'ny `docker push`.
- Mampiasa `docker pull` ary mampandeha container avy amin'ny image ao amin'ny Docker Hub.

## Tontolo nampiasaina

- Docker Engine ao amin'ny Linux environment (`controlplane`)
- Docker Hub username: `aloha1920`
- Docker Hub repository: `aloha1920/my-nginx`
- Base image: `nginx:alpine`

## 1. Nisintona base image

Tsy nisy image teo an-toerana tamin'ny fiandohan'ny lab, ka nosintonina ny Nginx Alpine:

```bash
docker pull nginx:alpine
docker images
```

Voamarina fa hita ny `nginx:alpine`.

## 2. Namorona tag vaovao

```bash
docker tag nginx:alpine my-nginx:v1
docker images
```

Niseho ny `my-nginx:v1` sy `nginx:alpine` izay samy nanana Image ID `ad0c3809e9f9`.

Ny tag dia anarana manondro image iray; tsy midika hoe nanao image copy misaraka.

## 3. Namorona Docker Hub repository

Niditra tao amin'ny Docker Hub tamin'ny kaonty `aloha1920` ary namorona repository:

- Repository: `my-nginx`
- Full name: `aloha1920/my-nginx`
- Visibility: Public
- Description: `Docker Lab 09 - Image Tagging and Docker Hub practice`

Rohy: https://hub.docker.com/r/aloha1920/my-nginx

## 4. Nanao Docker login

```bash
docker login
```

Nampiasaina ny web-based device authentication ary nahazo:

```text
Login Succeeded
```

Nisy warning fa voatahiry tsy misy encryption ao amin'ny `/root/.docker/config.json` ny credentials. Tokony hampiasaina credential helper amin'ny tontolo tena ampiasaina, ary tsy tokony zaraina io rakitra io.

## 5. Nanomana tag ho an'ny Docker Hub

```bash
docker tag my-nginx:v1 aloha1920/my-nginx:v1
docker images
```

Voamarina fa mitovy Image ID `ad0c3809e9f9` ny `aloha1920/my-nginx:v1`, `my-nginx:v1`, ary `nginx:alpine`.

## 6. Nampakatra image (push)

```bash
docker push aloha1920/my-nginx:v1
```

Nahomby ny push. Nampiseho `Mounted from library/nginx` ho an'ny layers efa nisy tao amin'ny registry izy, ary namoaka digest:

```text
sha256:149bd83cf862023d8189bb46aa5f10e54283d4c49bdd133c68983665f8698d57
```

Nohamarinin'ny Docker Hub UI fa hita ao amin'ny Tags ny `v1`, miaraka amin'ny platform `linux/amd64` sy compressed size 27.48 MB.

Tags page: https://hub.docker.com/r/aloha1920/my-nginx/tags

## 7. Nanao pull sy test

```bash
docker pull aloha1920/my-nginx:v1
```

Ny valiny dia:

```text
Status: Image is up to date for aloha1920/my-nginx:v1
```

Midika izany fa efa nisy ilay tag tao amin'ny local Docker Engine ary nifanaraka tamin'ny registry. Tsy nisy layer vaovao nila nosintonina tamin'io pull io.

Avy eo nampandehanana container tamin'ilay image:

```bash
docker run -d --name nginx-hub-test -p 8082:80 aloha1920/my-nginx:v1
docker ps
```

Voamarina fa `Up` ilay container ary nampifandraisina tamin'ny port `8082` an'ny host ny port `80` ao anaty container.

Fitsapana HTTP:

```bash
curl http://localhost:8082
```

Nahazo ny pejy default Nginx `Welcome to nginx!`, ka voamarina fa namaly HTTP ilay container.

## 8. Cleanup

```bash
docker stop nginx-hub-test
docker rm nginx-hub-test
docker ps -a
```

Vita ny cleanup: tsy nisy container tavela tao amin'ny lisitra. Notazonina ny Docker images sy ny image ao amin'ny Docker Hub.

## Zavatra nianarana

1. Ny tag dia manome anarana/version ho an'ny image iray.
2. Ny anaran'ny image alefa ao amin'ny Docker Hub dia tokony ahitana ny username/repository, ohatra `aloha1920/my-nginx:v1`.
3. Ny `docker login` dia manamarina ny kaonty alohan'ny push.
4. Ny `docker push` dia mampakatra image ao amin'ny registry.
5. Ny `docker pull` dia misintona image avy amin'ny registry; raha efa vaovao ilay local image dia mety hiteny hoe `Image is up to date`.
6. Azo ampandehanana container mivantana avy amin'ny image nomena anarana Docker Hub.

## Sata

**Vita sy voasedra.** Voamarina tao amin'ny Docker Hub ny tag `v1`, nahomby ny push, pull check, ary HTTP test an'ny container.
