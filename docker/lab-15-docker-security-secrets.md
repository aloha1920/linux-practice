# Docker Lab 15 — Docker Security & Secrets

## Tanjona

Mampihatra fiarovana fototra amin'ny Docker application:

- Mitahiry secret ivelan'ny Docker image sy ny environment variables.
- Mampiasa Docker Compose file-based secrets.
- Mampandeha application amin'ny non-root user.
- Mametra ny filesystem ho read-only.
- Manala Linux capabilities tsy ilaina.
- Mampiasa no-new-privileges.
- Mamela toerana vonjimaika azo soratana amin'ny tmpfs.
- Miaro ny secret tsy ho tafiditra ao amin'ny Git.

## Environment

- Ubuntu 24.04.5 LTS
- Docker Engine 29.1.3
- Docker Compose standalone 1.29.2 (docker-compose)
- Working directory: ~/docker-lab15

Fanamarihana: Nampiasa docker-compose (Compose V1) satria tsy napetraka ny Compose V2 plugin tamin'ity environment ity.

## 1. Project structure

    docker-lab15/
    ├── app/
    │   ├── app.py
    │   └── Dockerfile
    ├── secrets/
    │   └── db_password
    ├── .gitignore
    └── docker-compose.yml

Ny rakitra secrets/db_password dia natao local ihany ary tsy tokony halefa any GitHub.

## 2. Secret file sy permissions

Noforonina ny secret file ary noferana ny permissions. Ho an'ny ohatra, nampiasaina ny baiko:

    chmod 600 secrets/db_password

Rehefa nomanina hampandeha ny application amin'ny UID 10001 dia novaina ny tompony sy ny permissions:

    chown 10001:2000 secrets/db_password
    chmod 400 secrets/db_password
    ls -ln secrets/

Vokatra voamarina: mode 400, owner UID 10001 ary group GID 2000.

Aza mampiasa ilay ohatra password amin'ny production. Ampiasao secret tena izy voatahiry sy tantanana araka ny politikam-piarovana.

## 3. Python application

Ny app/app.py dia mamaky ny secret avy amin'ny /run/secrets/db_password.

Ny HTTP endpoint GET / dia mamerina fotsiny raha misy ilay secret ary azo vakina. Tsy mamerina ny tena secret amin'ny response izy.

Ny application dia mampiasa Python standard library HTTPServer, ka tsy mila third-party dependencies.

## 4. Dockerfile sy non-root user

Ny app/Dockerfile dia mifototra amin'ny python:3.12-slim ary mamorona:

- appuser, UID 10001
- appgroup, GID 2000

Ny application file dia natao ho readable ho an'ny non-root user:

    chmod 644 app/app.py

Voamarina tao amin'ny container:

    docker-compose exec app id

Vokatra:

    uid=10001(appuser) gid=2000(appgroup) groups=2000(appgroup)

## 5. Docker Compose secrets sy security settings

Ny docker-compose.yml dia mampiasa ireto:

- secrets: mampiditra ny secret ao amin'ny container amin'ny toerana /run/secrets/db_password.
- read_only: true: mametra ny root filesystem an'ny container ho read-only.
- cap_drop: ALL: manala ny Linux capabilities rehetra amin'ilay container.
- no-new-privileges:true: manakana ny process tsy hahazo privileges fanampiny.
- tmpfs: /tmp: mamela toerana vonjimaika azo soratana, nefa tsy manokatra ny filesystem manontolo.
- restart: unless-stopped: mamerina mampandeha ny service raha mijanona tsy nomanina.

Ny Compose service dia mamoaka ny application amin'ny host port 8081, ary mihaino amin'ny container port 8000.

### Compose configuration

    version: "3.9"

    services:
      app:
        build: ./app
        ports:
          - "8081:8000"
        secrets:
          - db_password
        read_only: true
        cap_drop:
          - ALL
        security_opt:
          - no-new-privileges:true
        tmpfs:
          - /tmp
        restart: unless-stopped

    secrets:
      db_password:
        file: ./secrets/db_password

Fanamarihana momba ny secrets: Ity dia file-based Compose secret amin'ny local Compose environment. Tsy mitovy amin'ny Docker Swarm secrets izay tantanana amin'ny Swarm orchestration. Ny file-based secret dia mbola rakitra eo amin'ny host; arovy ny host filesystem, ny backup ary ny permissions. Aza heverina fa voatahiry encrypted ho azy ao amin'ny host ilay izy.

## 6. Configuration sy startup

Nohamarinina ny Compose configuration:

    docker-compose config

Natsangana ny image ary natomboka ny container:

    docker-compose up -d --build
    docker-compose ps

Voamarina fa Up ny docker-lab15_app_1, ary navoaka tamin'ny host port 8081 ny application.

## 7. Security tests

### Secret access

    curl http://localhost:8081

Vokatra voamarina:

    {"application": "Docker Lab 15", "secret_exists": true, "secret_loaded": true}

### Tsy ao amin'ny environment variables ny password

    docker-compose exec app sh -c 'env | grep -i password || echo "No password environment variable found"'

Vokatra:

    No password environment variable found

### Non-root user

    docker-compose exec app id

Vokatra:

    uid=10001(appuser) gid=2000(appgroup) groups=2000(appgroup)

### Read-only filesystem

    docker-compose exec app sh -c 'touch /app/test.txt'

Vokatra:

    touch: cannot touch '/app/test.txt': Read-only file system

### Temporary write ao amin'ny tmpfs

    docker-compose exec app sh -c 'touch /tmp/test.txt && echo "Temporary write successful"'

Vokatra:

    Temporary write successful

### Container security options

    docker inspect docker-lab15_app_1 --format 'CapDrop={{json .HostConfig.CapDrop}} SecurityOpt={{json .HostConfig.SecurityOpt}} ReadonlyRootfs={{.HostConfig.ReadonlyRootfs}}'

Vokatra:

    CapDrop=["ALL"] SecurityOpt=["no-new-privileges:true"] ReadonlyRootfs=true

## 8. Miaro secrets amin'ny Git

Noforonina ny .gitignore:

    secrets/
    .env
    *.env

Natsangana ny local Git repository ary nohamarinina ny ignore rule:

    git init
    git check-ignore -v secrets/db_password

Vokatra:

    .gitignore:1:secrets/   secrets/db_password

Ny status farany dia nampiseho:

    ?? .gitignore
    ?? app/
    ?? docker-compose.yml
    !! secrets/

Ny !! secrets/ dia manondro fa ignored ilay secrets directory.

Zava-dehibe: Ny .gitignore dia tsy manala secret efa voarakitra tao amin'ny Git history. Raha efa commit-na ny secret dia mila esorina amin'ny history araka ny tokony ho izy ary soloina (rotate) ilay credential.

## Vokatra

Vita sy voasedra ny Docker Lab 15 — Docker Security & Secrets.

- Nampiasa file-based Compose secret.
- Nohamarinin'ny application fa afaka mamaky secret nefa tsy mamoaka azy.
- Nohamarinina fa tsy ao amin'ny environment variables ilay password.
- Nampandeha application tamin'ny non-root UID 10001.
- Nohamarinin'ny read_only, cap_drop: ALL ary no-new-privileges.
- Nampiasa tmpfs ho an'ny temporary files.
- Nohamarinina fa voasakana amin'ny Git ny secrets directory.

## Fanamarihana momba ny production

- Aza mitahiry production secrets ao amin'ny repository na ao amin'ny Docker image.
- Arovy ny secret files eo amin'ny host, ny backups ary ny permissions.
- Ampiasao secret manager mifanaraka amin'ny production environment.
- Ataovy kely indrindra ny privileges sy capabilities ilain'ny container.
- Ampiharo image scanning, patching, logging ary monitoring ho ampahany amin'ny security lifecycle.
