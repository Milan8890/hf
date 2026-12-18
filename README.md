## 1. Applikáció
Egy egyszerű 2 rétegő alkalmazás, ami egy weblapon ad leehtőséget a szerveren futó python applikáció egyes funkcióival való interaktálásra.

- nginx:
    - statiksu weboldal 3 gombbal, message, info, compute
        - message: egyszerű üzenet a backend-től
        - info: backend adatai
        - compute: elindít egy CPU intenzív feladatot a backend-en
        - 31111 portot használ
- python:
    - 2 módban működik a backend
        - server: flask app ami Get requesteket fogad és azokra ad válaszokat
        - load-generator: a server verziójának generál feladatokat

## 2 Diagram


## 3 python image létrehozása
A python image-t ezzel lehet build-elni:
docker build -t <NÉV>:1.0 .
Viszont docker hub-ra fel van töltve 2 verzió: "mimi8890/python-homework" néven 1.0 és 2.0 verziókkal

## 4 k8s deploy
helm template lpdc71app ./helm/webapp --namespace lpdc71


## 5 Load generation
A python backend alternatív futása, amikor APP_MODE=load-generator
3 állítható változója van, amiket a values.yaml-ben lehet módosítani:
- requestInterval: 2 hívás közötti idő
- computeDuration: maximum idő amit az app egy számítással tölt
- concurrentRequests: hány egyszerre elküldendő hívás legyen

## 6 Resources

## 7 HPA

## 8 Fault tolerance

## 9 Helm

## 10 Tests
