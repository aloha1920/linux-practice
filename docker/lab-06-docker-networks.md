# Docker Lab 06 – Docker Networks

## Tanjona
Hianatra mamorona Docker network sy mampifandray containers amin'ny network iray mba hahafahan'izy ireo mifandray.

## 1. Mamorona Network

```bash
docker network create lab06-network
docker network ls
```

Network noforonina: `lab06-network`

Driver: `bridge`

## 2. Mamorona Containers

```bash
docker run -dit --name lab06-container1 --network lab06-network ubuntu:24.04

docker run -dit --name lab06-container2 --network lab06-network ubuntu:24.04
```

## 3. Mametraka Ping

```bash
docker exec lab06-container1 apt-get update
docker exec lab06-container1 apt-get install -y iputils-ping

docker exec lab06-container2 apt-get update
docker exec lab06-container2 apt-get install -y iputils-ping
```

## 4. Mitsapa ny Fifandraisana

Avy amin'ny container1 mankany container2:

```bash
docker exec lab06-container1 ping -c 4 lab06-container2
```

Vokatra: 4 packets transmitted, 4 received, 0% packet loss.

Avy amin'ny container2 mankany container1:

```bash
docker exec lab06-container2 ping -c 4 lab06-container1
```

Vokatra: 4 packets transmitted, 4 received, 0% packet loss.

## 5. Manamarina ny Network

```bash
docker network inspect lab06-network
```

Vokatra voamarina:
- Network: `lab06-network`
- Driver: `bridge`
- Subnet: `172.18.0.0/16`
- Gateway: `172.18.0.1`
- container1 IP: `172.18.0.2`
- container2 IP: `172.18.0.3`

## 6. Fanamarinana Farany

```bash
docker ps
docker network ls
```

Samy mandeha ny containers roa ary mbola misy ny `lab06-network`.

## Fehiny

Vita soa aman-tsara ny Docker Lab 06. Voasedra fa afaka mifandray amin'ny alalan'ny anaran'ny container ireo containers roa rehefa ao anatin'ny Docker bridge network iray.

**Status: PASSED**
