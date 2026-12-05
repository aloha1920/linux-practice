# Docker Lab 05 — Faharetan'ny angona amin'ny alalan'ny Volume

## 1. Tanjona

Hianatra mampiasa Docker Volume mba hitahirizana angona na dia esorina aza ny container.

## 2. Famoronana Volume

Baiko nampiasaina:

docker volume create lab05-data

Fanamarinana:

docker volume ls

Vokatra: Voaforona ny volume `lab05-data`.

## 3. Famoronana Container

docker run -dit --name lab05-container \
  -v lab05-data:/data \
  ubuntu:24.04

Nampifandraisina tamin'ny `/data` ny volume.

## 4. Fanoratana Angona

docker exec lab05-container sh -c \
  'echo "Docker Lab 05 - Persistent Data Test" > /data/test.txt'

Famakiana:

docker exec lab05-container cat /data/test.txt

Vokatra:

Docker Lab 05 - Persistent Data Test

## 5. Fanesorana ny Container Voalohany

docker rm -f lab05-container

Fanamarinana:

docker ps -a

Vokatra: Voafafa ny container voalohany.

## 6. Famoronana Container Vaovao

docker run -dit --name lab05-container-2 \
  -v lab05-data:/data \
  ubuntu:24.04

Famakiana ilay angona teo aloha:

docker exec lab05-container-2 cat /data/test.txt

Vokatra:

Docker Lab 05 - Persistent Data Test

## 7. Fanamarinana Farany

docker volume inspect lab05-data

docker ps -a

Vokatra:
- Mbola misy ny volume `lab05-data`.
- Mandeha ny `lab05-container-2`.
- Mbola azo vakina ilay angona nosoratana tao amin'ny container voalohany.

## 8. Fehin-kevitra

Voaporofo fa tsy very ny angona voatahiry ao amin'ny Docker Volume rehefa esorina ny container.

**Sata: Vita sy voasedra ny Docker Lab 05.**

Toerana nanaovana ny fanazaran-tena: Killercoda Docker Playground.
