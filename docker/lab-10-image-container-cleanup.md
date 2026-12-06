# Docker Lab 10 — Image Cleanup & Container Cleanup

## Tanjona

Mianatra manadio Docker containers sy images tsy ilaina, ary mampiasa `docker system df` sy `docker system prune` hijerena sy hanadiovana resources.

## 1. Hijery ny fampiasana toerana

```bash
docker system df
docker images
```

Tamin'ny voalohany dia image iray no hita tao amin'ny Docker Engine, saingy nisy tags telo nitondra image ID iray ihany: `aloha1920/my-nginx:v1`, `my-nginx:v1`, ary `nginx:alpine`.

## 2. Manala image tags

```bash
docker image rm my-nginx:v1
docker image rm nginx:alpine
docker system df
docker image rm aloha1920/my-nginx:v1
docker images
docker system df
```

Nesorina tsirairay ireo tags. Mbola nisy image tavela raha mbola nanondro azy ny `aloha1920/my-nginx:v1`. Rehefa nesorina io tag farany io dia voafafa ny image sy ny layers teo an-toerana. Tsy voafafa ny repository na image efa navoaka tao amin'ny Docker Hub.

## 3. Manala stopped containers

Namorona container fitsapana izay nijanona rehefa vita ny asany:

```bash
docker run --name cleanup-test hello-world
docker ps -a
docker container prune
docker ps -a
```

Nohamafisina tamin'ny `y` ny fanontaniana fanamafisana, ary nesorina ilay stopped container.

## 4. Manala images tsy ampiasaina

```bash
docker images -f dangling=true
docker images
docker image prune -a
```

Tsy nisy dangling images. Ny `hello-world:latest` ihany no image sisa, ka nesorina tamin'ny `docker image prune -a`. Nohamafisina tamin'ny `y` ny fanontaniana.

## 5. System cleanup

```bash
docker system df
docker system prune
```

Ny `docker system prune` dia manadio stopped containers, networks tsy ampiasaina, dangling images ary build cache tsy ampiasaina. Nohamafisina tamin'ny `y` ilay baiko; `0B` no toerana fanampiny voafafa satria efa nodiovina tamin'ny dingana teo aloha ireo resources.

**Fanamarinana farany:**

```bash
docker system df
```

| Resource | Total | Active | Size | Reclaimable |
|---|---:|---:|---:|---:|
| Images | 0 | 0 | 0B | 0B |
| Containers | 0 | 0 | 0B | 0B |
| Local Volumes | 0 | 0 | 0B | 0B |
| Build Cache | 0 | 0 | 0B | 0B |

## 6. Baiko ilaina tadidina

| Baiko | Asa ataony |
|---|---|
| `docker system df` | Mampiseho ny fampiasana toerana an'ny Docker |
| `docker images` | Mampiseho ny images eo an-toerana |
| `docker image rm IMAGE` | Manala image na tag eo an-toerana |
| `docker container prune` | Manala stopped containers |
| `docker image prune` | Manala dangling images |
| `docker image prune -a` | Manala images rehetra tsy ampiasain'ny container |
| `docker system prune` | Manadio stopped containers, unused networks, dangling images ary build cache |

## Fampitandremana

- Jereo amin'ny `docker system df`, `docker ps -a` ary `docker images` aloha izay ho voafafa.
- Ny `docker image prune -a` dia mety hamafa images mbola ilaina amin'ny asa manaraka raha tsy misy container mampiasa azy.
- Ny `docker system prune` mahazatra dia tsy manala volumes. Aza mampiasa `--volumes` raha tsy azonao antoka fa tsy ilaina intsony ny angona ao anatiny.
- Ny fanesorana image eo an-toerana dia tsy midika hoe voafafa ao amin'ny Docker Hub ilay image navoaka.

## Vokatra

Vita sy voasedra ny fanadiovana images sy containers. Nohamarinina fa tsy nisy images, containers, local volumes na build cache tavela tao amin'ny environment tamin'ny farany.
