# Docker Lab 11 — Dockerfile Best Practices

## Tanjona

Mianatra manoratra Dockerfile azo antoka sy mora averina build, mampihena ny build context, mampiasa metadata sy port documentation, ary mampandeha application amin'ny non-root user.

## 1. Mamorona ny project

~~~bash
mkdir -p ~/docker-lab11
cd ~/docker-lab11
~~~

## 2. Mamorona ny pejy HTML

~~~bash
echo '<h1>Welcome to Docker Lab 11!</h1><p>Dockerfile Best Practices</p>' > index.html
~~~

Nohitsiana ho 644 ny permission an'ny HTML mba hahafahan'ny Nginx non-root mamaky azy:

~~~bash
chmod 644 index.html
~~~

## 3. Dockerfile voalohany

~~~dockerfile
FROM nginx:alpine

WORKDIR /usr/share/nginx/html

COPY index.html .
~~~

Namboarina sy nojerena ny image voalohany:

~~~bash
docker build -t lab11-nginx:v1 .
docker images lab11-nginx
~~~

## 4. Manampy .dockerignore

~~~text
.git
.gitignore
*.log
*.tmp
.env
~~~

Ny .dockerignore dia manaisotra ireo rakitra tsy ilaina amin'ny build context. Tamin'ny build tatỳ aoriana dia 31B ny build context nalefa, araka ny output-n'ny Docker.

## 5. Non-root container

Nosedraina ny fampidirana USER nginx tamin'ny nginx:alpine, saingy tsy afaka namorona ny /var/cache/nginx/client_temp ilay process noho ny permission denied. Nampiseho izany fa tsy ampy ny manova user fotsiny raha tsy mifanaraka amin'izany ny filesystem sy ny configuration.

Nifindra tamin'ny image natao ho an'ny non-root execution isika:

~~~dockerfile
FROM nginxinc/nginx-unprivileged:alpine

WORKDIR /usr/share/nginx/html

COPY index.html .
~~~

Ny nginx-unprivileged dia mampiasa port 8080 ao anaty container. Rehefa nisy 403 Forbidden dia hita fa 600 ny permission an'ny index.html; nohitsiana ho 644 ary naverina natao build ny image. Nahomby ny HTTP test taorian'izay.

## 6. Dockerfile nohatsaraina

Nampidirina ny metadata LABEL sy ny port declaration EXPOSE:

~~~dockerfile
FROM nginxinc/nginx-unprivileged:alpine@sha256:b5047b9b76845eac124358373c6852377c52e4b05834a47647e955dd91cb8f1e
LABEL maintainer="aloha1920" version="1.0" description="Docker Lab 11 Best Practices"

EXPOSE 8080

WORKDIR /usr/share/nginx/html

COPY index.html .
~~~

- LABEL dia mitahiry metadata momba ny image.
- EXPOSE 8080 dia manoratra ao amin'ny image metadata fa mihaino amin'ny port 8080 ny application. Tsy mamoaka port ho azy izy; -p no manao port publishing.
- WORKDIR dia mametraka ny working directory.
- COPY no safidy mazava amin'ny fandikana rakitra avy amin'ny build context.
- Ny digest pinning dia miantoka fa ilay base image mitovy no ampiasaina amin'ny build, fa tsy miankina amin'ny tag mety hiova.

## 7. Build sy fanamarinana ny image

Natao build ny image farany:

~~~bash
docker build -t lab11-nginx:v7 .
~~~

Nohamarinina ny labels sy ny exposed port:

~~~bash
docker inspect lab11-nginx:v5 --format='{{json .Config.Labels}}'
docker inspect lab11-nginx:v6 --format='{{json .Config.ExposedPorts}}'
~~~

Nasehon'ny inspect fa voatahiry ny maintainer, version, description ary 8080/tcp.

## 8. Mampandeha sy mitsapa ny container farany

~~~bash
docker run -d --name lab11-container -p 8080:8080 lab11-nginx:v7
curl http://localhost:8080
docker exec lab11-container whoami
docker inspect lab11-container --format='User={{.Config.User}} Ports={{json .NetworkSettings.Ports}}'
docker ps --filter name=lab11-container
~~~

**Vokatra voamarina:**

- curl dia namerina ny HTML: <h1>Welcome to Docker Lab 11!</h1><p>Dockerfile Best Practices</p>.
- whoami dia namerina nginx; ny container dia tsy mandeha amin'ny root.
- docker inspect dia nampiseho UID 101 sy port mapping 8080:8080.
- docker ps dia nampiseho ny container lab11-container ao amin'ny status Up.

## 9. Baiko sy directives ilaina tadidina

| Baiko / Instruction | Asa ataony |
|---|---|
| FROM | Misafidy base image |
| LABEL | Manampy metadata amin'ny image |
| WORKDIR | Mametraka working directory |
| COPY | Mandika rakitra ao amin'ny image |
| EXPOSE | Manoratra port ao amin'ny image metadata |
| .dockerignore | Manilika rakitra amin'ny build context |
| docker build -t NAME:TAG . | Manamboatra image |
| docker inspect IMAGE | Mijery metadata an'ny image |
| docker exec CONTAINER whoami | Manamarina ny user ao amin'ny container |
| curl http://localhost:8080 | Mitsapa ny HTTP endpoint |

## Fampitandremana sy lesona

- Aza mihevitra fa ampy ny USER nginx amin'ny image rehetra; mila mifanaraka amin'ny user ny permissions sy ny toerana ilain'ny application.
- Omeo permission mamaky fotsiny izay ilain'ny web server; tamin'ity lab ity dia 644 no nety tamin'ny HTML static.
- Ny EXPOSE dia documentation/metadata, fa tsy mitovy amin'ny -p izay mamoaka port amin'ny host.
- Ny digest pinning dia manampy reproducibility, saingy mila fanavaozana voafehy rehefa misy base image vaovao sy patch security.
- Safidio ny COPY raha tsy ilaina manokana ny fihetsika fanampiny an'ny ADD.

## Vokatra

Vita sy voasedra ny Docker Lab 11 — Dockerfile Best Practices. Nahomby ny build farany, ny HTTP test, ny fanamarinana non-root user, ny labels, ny exposed port ary ny container status.
